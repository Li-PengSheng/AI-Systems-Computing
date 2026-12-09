#include "lab/bench.hpp"
#include "lab/smoke.hpp"
#include "lab/test.hpp"

#include <cmath>
#include <iostream>
#include <vector>

namespace {

void test_smoke_array_sum() {
    std::vector<float> buf(1024, 0.0f);
    lab::smoke::fill_sequence(buf, 1.0f);
    // sum(0..1023) = 1023 * 1024 / 2 = 523776
    const double sum = lab::smoke::sum_array(buf);
    LAB_CHECK(std::abs(sum - 523776.0) < 1e-6);
}

void test_bench_stats() {
    const auto stats = lab::bench::compute_stats({10.0, 20.0, 30.0, 40.0, 50.0});
    LAB_CHECK(stats.count == 5);
    LAB_CHECK(std::abs(stats.min_ns - 10.0) < 1e-9);
    LAB_CHECK(std::abs(stats.median_ns - 30.0) < 1e-9);
    LAB_CHECK(std::abs(stats.mean_ns - 30.0) < 1e-9);
    LAB_CHECK(std::abs(stats.max_ns - 50.0) < 1e-9);
}

}  // namespace

int main() {
    test_smoke_array_sum();
    test_bench_stats();
    std::cout << "[PASS] cpp_cache.smoke (" << lab::smoke::library_version() << ")\n";
    return 0;
}
