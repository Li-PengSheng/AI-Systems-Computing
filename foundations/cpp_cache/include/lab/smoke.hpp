#pragma once

#include <cstddef>
#include <span>
#include <string_view>

namespace lab::smoke {

/// Return library identifier for multi-file link verification.
std::string_view library_version();

/// Compute double-precision sum of an immutable float span (reference baseline).
double sum_array(std::span<const float> data);

/// Populate deterministic test pattern for smoke verification.
void fill_sequence(std::span<float> data, float scale = 1.0f);

}  // namespace lab::smoke
