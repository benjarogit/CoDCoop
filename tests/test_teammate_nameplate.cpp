#include "../src/teammate_nameplate.h"

#include <cassert>
#include <cmath>
#include <limits>

using teammate_nameplate::Position;
using teammate_nameplate::Project;
using teammate_nameplate::View;

int main()
{
    const View viewport{
        0, 0, 640, 480, 90, 90, {0, 0, 0},
        {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, 100, 0,
    };
    const float center[] = {100, 0, 0};
    const float highAndLeft[] = {100, 25, 25};
    const float behind[] = {-100, 0, 0};
    const float offscreen[] = {100, 150, 0};
    const float invalid[] = {100, std::numeric_limits<float>::quiet_NaN(), 0};
    Position position{};
    assert(Project(viewport, center, false, position));
    assert(position.x == 320 && position.y == 240);
    const float nearScale = position.textScale;
    assert(std::fabs(nearScale - 0.23f) < 0.001f);
    const float midRange[] = {896, 0, 0};
    const float farRange[] = {1535, 0, 0};
    const float outOfRange[] = {1536, 0, 0};
    const float diagonalOutOfRange[] = {1480, 450, 0};
    assert(Project(viewport, midRange, false, position));
    assert(std::fabs(position.textScale - 0.195f) < 0.001f);
    assert(Project(viewport, farRange, false, position));
    assert(std::fabs(position.textScale - 0.16f) < 0.001f);
    assert(!Project(viewport, outOfRange, false, position));
    assert(!Project(viewport, diagonalOutOfRange, false, position));

    assert(Project(viewport, highAndLeft, false, position));
    assert(std::fabs(position.x - 240) < 0.01f);
    assert(std::fabs(position.y - 180) < 0.01f);
    assert(!Project(viewport, behind, false, position));
    assert(!Project(viewport, offscreen, false, position));
    assert(!Project(viewport, invalid, false, position));

    View widescreen = viewport;
    widescreen.width = 1280;
    widescreen.height = 720;
    assert(Project(widescreen, highAndLeft, true, position));
    assert(std::fabs(position.x - (320 - 640.0f / 6.0f)) < 0.01f);
    assert(std::fabs(position.y - 180) < 0.01f);
    assert(position.textScale == nearScale);

    View inset = viewport;
    inset.x = 80;
    inset.y = 60;
    inset.width = 480;
    inset.height = 360;
    assert(Project(inset, highAndLeft, false, position));
    assert(std::fabs(position.x - 260) < 0.01f);
    assert(std::fabs(position.y - 195) < 0.01f);
    inset.flags = 1;
    assert(!Project(inset, center, false, position));
}
