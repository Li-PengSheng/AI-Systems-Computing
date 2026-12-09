add_library(lab_cpp_cache STATIC
    src/bench.cpp
    src/smoke.cpp
    src/tensor_buffer.cpp
)

target_include_directories(lab_cpp_cache
    PUBLIC
        ${CMAKE_CURRENT_SOURCE_DIR}/include
)

target_compile_features(lab_cpp_cache PUBLIC cxx_std_20)

if(MSVC)
    target_compile_options(lab_cpp_cache PUBLIC /W4)
else()
    target_compile_options(lab_cpp_cache PUBLIC -Wall -Wextra -Wpedantic)
    if(LAB_WARNINGS_AS_ERRORS)
        target_compile_options(lab_cpp_cache PUBLIC -Werror)
    endif()
    if(LAB_ENABLE_ASAN)
        target_compile_options(lab_cpp_cache PUBLIC -fsanitize=address,undefined -fno-omit-frame-pointer)
        target_link_options(lab_cpp_cache PUBLIC -fsanitize=address,undefined)
    endif()
endif()

if(LAB_BUILD_TESTS)
    add_executable(test_smoke tests/test_smoke.cpp)
    target_link_libraries(test_smoke PRIVATE lab_cpp_cache)
    add_test(NAME cpp_cache.smoke COMMAND test_smoke)

    add_executable(test_tensor_buffer tests/test_tensor_buffer.cpp)
    target_link_libraries(test_tensor_buffer PRIVATE lab_cpp_cache)
    add_test(NAME cpp_cache.tensor_buffer COMMAND test_tensor_buffer)
endif()

if(LAB_BUILD_BENCHMARKS)
    add_executable(bench_smoke benchmarks/bench_smoke.cpp)
    target_link_libraries(bench_smoke PRIVATE lab_cpp_cache)

    add_executable(bench_cache_stride benchmarks/bench_cache_stride.cpp)
    target_link_libraries(bench_cache_stride PRIVATE lab_cpp_cache)

    add_executable(bench_matmul benchmarks/bench_matmul.cpp)
    target_link_libraries(bench_matmul PRIVATE lab_cpp_cache)
endif()
