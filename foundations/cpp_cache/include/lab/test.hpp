#pragma once

#include <cstdlib>
#include <iostream>

#define LAB_CHECK(cond)                                                          \
    do {                                                                         \
        if (!(cond)) {                                                           \
            std::cerr << "[FAIL] " << __FILE__ << ":" << __LINE__                \
                      << " check failed: " << #cond << "\n";                     \
            std::abort();                                                        \
        }                                                                        \
    } while (false)
