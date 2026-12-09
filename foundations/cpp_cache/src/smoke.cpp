#include "lab/smoke.hpp"

namespace lab::smoke {

std::string_view library_version() {
    return "lab_cpp_cache/0.1.0";
}

double sum_array(std::span<const float> data) {
    double acc = 0.0;
    for (float val : data) {
        acc += static_cast<double>(val);
    }
    return acc;
}

void fill_sequence(std::span<float> data, float scale) {
    for (std::size_t i = 0; i < data.size(); ++i) {
        data[i] = static_cast<float>(i % 1024) * scale;
    }
}

}  // namespace lab::smoke
