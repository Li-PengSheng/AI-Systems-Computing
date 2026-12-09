#include "lab/tensor_buffer.hpp"
#include "lab/test.hpp"

#include <iostream>

namespace {

void test_starter_construction() {
    lab::TensorBuffer2D buf(2, 3, 1.5f);
    LAB_CHECK(buf.rows() == 2);
    LAB_CHECK(buf.cols() == 3);
    LAB_CHECK(buf.size() == 6);

    const auto view = buf.view();
    LAB_CHECK(view.rows == 2);
    LAB_CHECK(view.cols == 3);
    LAB_CHECK(view.stride_row == 3);
    LAB_CHECK(view.stride_col == 1);
    LAB_CHECK(view.data.data() == buf.span().data());
}

// TODO(Stage1-Week1): Add tests for:
// 1. Copy independence (mutating copy does not mutate original).
// 2. Move semantics (destination owns data, source satisfies contract).
// 3. Reallocation invalidation rule (capacity check + reserve(capacity() + 1)).
// 4. Out-of-bounds rejection.
// 5. Non-square transpose view (rows/cols & strides swapped, shares underlying data).
// 6. Mutex vs atomic minimal concurrency test (Module 6).

}  // namespace

int main() {
    test_starter_construction();
    std::cout << "[PASS] cpp_cache.tensor_buffer (starter)\n";
    return 0;
}
