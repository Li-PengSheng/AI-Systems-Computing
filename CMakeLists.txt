cmake_minimum_required(VERSION 3.22)

project(ai_compute_systems_lab VERSION 0.1.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

option(LAB_BUILD_TESTS "Build C++ unit tests" ON)
option(LAB_BUILD_BENCHMARKS "Build C++ benchmark executables" ON)
option(LAB_ENABLE_ASAN "Enable AddressSanitizer and UndefinedBehaviorSanitizer" OFF)
option(LAB_WARNINGS_AS_ERRORS "Treat compiler warnings as errors" OFF)

if(LAB_BUILD_TESTS)
    include(CTest)
endif()

add_subdirectory(foundations/cpp_cache)
