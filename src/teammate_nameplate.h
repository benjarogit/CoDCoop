#pragma once

#include <algorithm>
#include <cmath>
#include <cstddef>
#include <cstdint>

namespace teammate_nameplate {

inline constexpr float NearTextScale = 0.23f;
inline constexpr float FarTextScale = 0.16f;

// The prefix of refdef used by the scene syscall in the pinned CoD SP
// and UO SP engines. The area mask and remaining renderer data stay opaque.
struct View {
    int x, y, width, height;
    float fovX, fovY;
    float origin[3], axis[3][3];
    int time, flags;
};

static_assert(offsetof(View, origin) == 0x18);
static_assert(offsetof(View, axis) == 0x24);
static_assert(offsetof(View, flags) == 0x4c);

struct Position {
    float x, y, textScale;
};

inline float Dot(const float* a, const float* b)
{
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
}

// Return a position in the native text renderer's 480-high virtual space.
// The widescreen renderer keeps equal horizontal and vertical scale.
inline bool Project(const View& view, const float point[3], bool widescreen, Position& out)
{
    if (view.flags & (1 | 8) || view.width <= 0 || view.height <= 0 || view.width > 16384 ||
        view.height > 16384 || view.x < 0 || view.y < 0 || view.x > 16384 || view.y > 16384 ||
        !(view.fovX > 1 && view.fovX < 179 && view.fovY > 1 && view.fovY < 179))
        return false;

    const float delta[] = {
        point[0] - view.origin[0], point[1] - view.origin[1], point[2] - view.origin[2],
    };
    constexpr float nearDistance = 256.0f;
    constexpr float maxDistance = 1536.0f;
    const float distanceSquared = Dot(delta, delta);
    if (!(distanceSquared < maxDistance * maxDistance)) return false;

    // A nearby overlapping body has no useful label position.
    const float forward = Dot(delta, view.axis[0]);
    if (!(forward >= 12)) return false;
    constexpr float halfRadians = 0.00872664626f;
    const float horizontal = Dot(delta, view.axis[1]) / (forward * std::tan(view.fovX * halfRadians));
    const float vertical = Dot(delta, view.axis[2]) / (forward * std::tan(view.fovY * halfRadians));
    if (!(std::fabs(horizontal) < 0.95f && std::fabs(vertical) < 0.92f))
        return false;
    // The game view is centered inside the framebuffer, even with r_viewsize.
    const float framebufferW = view.width + 2.0f * view.x;
    const float framebufferH = view.height + 2.0f * view.y;
    const float xScale = widescreen ? 480.0f / framebufferH : 640.0f / framebufferW;
    out.x = 320.0f - horizontal * (0.5f * view.width) * xScale;
    out.y = 240.0f - vertical * (0.5f * view.height) * (480.0f / framebufferH);
    const float distance = std::max(nearDistance, std::sqrt(distanceSquared));
    const float fraction = (distance - nearDistance) / (maxDistance - nearDistance);
    out.textScale = NearTextScale + (FarTextScale - NearTextScale) * fraction;
    return true;
}

}  // namespace teammate_nameplate
