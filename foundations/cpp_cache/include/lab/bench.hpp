#pragma once

#include <cstddef>
#include <cstdint>
#include <string>
#include <vector>

namespace lab::bench {

/// Benchmark execution parameters matching Stage 1 Module 0 measurement rules.
struct BenchmarkConfig {
    std::string name{"unnamed"};
    std::string dtype{"float32"};
    std::size_t size{0};
    std::size_t warmup_runs{3};
    std::size_t measured_runs{10};
};

/// Summary statistics computed from raw timing samples (in nanoseconds).
struct BenchmarkStats {
    std::size_t count{0};
    double min_ns{0.0};
    double median_ns{0.0};
    double mean_ns{0.0};
    double p95_ns{0.0};
    double max_ns{0.0};
    double stddev_ns{0.0};
};

/// Complete benchmark output including raw samples and observable checksum.
struct BenchmarkResult {
    BenchmarkConfig config;
    std::vector<double> samples_ns;
    BenchmarkStats stats;
    double checksum{0.0};
    std::string build_mode;
    std::string compiler_info;
};

/// Compute summary statistics from a non-empty vector of duration samples (ns).
BenchmarkStats compute_stats(std::vector<double> samples_ns);

/// Serialize a list of BenchmarkResult records to JSON string.
std::string to_json(const std::vector<BenchmarkResult>& results);

/// Return current build mode string ("Debug", "Release", "RelWithDebInfo", etc.).
std::string detect_build_mode();

/// Return compiler identification string.
std::string detect_compiler_info();

/// Prevent dead-code elimination using an observable sink value without volatile in hot loops.
void observe_checksum(double value);

/// Run a callable `fn()` with warmup and repeated steady_clock timing.
/// `fn` must return a double checksum/observable value used to verify correctness & prevent DCE.
template <typename Fn>
BenchmarkResult run_benchmark(const BenchmarkConfig& config, Fn&& fn);

}  // namespace lab::bench

#include <chrono>

namespace lab::bench {

template <typename Fn>
BenchmarkResult run_benchmark(const BenchmarkConfig& config, Fn&& fn) {
    double last_checksum = 0.0;
    for (std::size_t i = 0; i < config.warmup_runs; ++i) {
        last_checksum = static_cast<double>(fn());
        observe_checksum(last_checksum);
    }

    std::vector<double> samples;
    samples.reserve(config.measured_runs);

    for (std::size_t i = 0; i < config.measured_runs; ++i) {
        const auto start = std::chrono::steady_clock::now();
        const double checksum = static_cast<double>(fn());
        const auto end = std::chrono::steady_clock::now();
        observe_checksum(checksum);
        last_checksum = checksum;

        const double elapsed_ns =
            std::chrono::duration<double, std::nano>(end - start).count();
        samples.push_back(elapsed_ns);
    }

    BenchmarkResult result;
    result.config = config;
    result.samples_ns = samples;
    result.stats = compute_stats(samples);
    result.checksum = last_checksum;
    result.build_mode = detect_build_mode();
    result.compiler_info = detect_compiler_info();
    return result;
}

}  // namespace lab::bench
