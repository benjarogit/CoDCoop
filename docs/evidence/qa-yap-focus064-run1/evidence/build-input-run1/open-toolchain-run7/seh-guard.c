unsigned long _exception_code(void);
#pragma intrinsic(_exception_code)
void guard_access(void (*work)(void *), void *context) {
    __try { work(context); }
    __except (_exception_code() == 0xc0000005u ? 1 : 0) {}
}
