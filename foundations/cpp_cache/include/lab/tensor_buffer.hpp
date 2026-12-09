#pragma once

#include <cstddef>
#include <span>
#include <vector>

namespace lab {

/**
 * Non-owning 2D strided view over contiguous or strided float storage.
 *
 * TODO(Stage1-Week1/2): Implement full bounds checking, row/col indexing
 * (`offset = row * stride_row + col * stride_col`), `is_contiguous()`,
 * and `transpose()` (swapping shape and strides without copying data).
 */
struct TensorView2D {
    std::span<const float> data;
    std::size_t rows{0};
    std::size_t cols{0};
    std::size_t stride_row{0};
    std::size_t stride_col{1};

    [[nodiscard]] std::size_t size() const noexcept { return rows * cols; }
    [[nodiscard]] bool empty() const noexcept { return size() == 0; }
};

/**
 * RAII owning 2D float tensor buffer backed by std::vector<float>.
 *
 * TODO(Stage1-Week1): Follow Rule of Zero where possible, validate shape,
 * expose `view()` / `mutable_view()`, and test Copy independence, Move
 * state, and reallocation view invalidation (`reserve(capacity + 1)`).
 */
class TensorBuffer2D {
  public:
    TensorBuffer2D() = default;
    TensorBuffer2D(std::size_t rows, std::size_t cols, float init_value = 0.0f);

    [[nodiscard]] std::size_t rows() const noexcept { return rows_; }
    [[nodiscard]] std::size_t cols() const noexcept { return cols_; }
    [[nodiscard]] std::size_t size() const noexcept { return data_.size(); }
    [[nodiscard]] std::size_t capacity() const noexcept { return data_.capacity(); }

    [[nodiscard]] std::span<const float> span() const noexcept { return data_; }
    [[nodiscard]] std::span<float> mutable_span() noexcept { return data_; }
    [[nodiscard]] TensorView2D view() const noexcept;

  private:
    std::size_t rows_{0};
    std::size_t cols_{0};
    std::vector<float> data_;
};

}  // namespace lab
