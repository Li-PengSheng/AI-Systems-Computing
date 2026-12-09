#include "lab/tensor_buffer.hpp"

#include <stdexcept>

namespace lab {

TensorBuffer2D::TensorBuffer2D(std::size_t rows, std::size_t cols, float init_value)
    : rows_(rows), cols_(cols), data_(rows * cols, init_value) {
    if ((rows == 0) != (cols == 0)) {
        throw std::invalid_argument("TensorBuffer2D: non-empty tensor cannot have a zero dimension");
    }
}

TensorView2D TensorBuffer2D::view() const noexcept {
    return TensorView2D{
        .data = std::span<const float>(data_),
        .rows = rows_,
        .cols = cols_,
        .stride_row = cols_,
        .stride_col = 1,
    };
}

}  // namespace lab
