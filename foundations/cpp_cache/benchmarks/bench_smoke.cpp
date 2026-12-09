#include "lab/bench.hpp"
#include "lab/smoke.hpp"

#include <charconv>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <optional>
#include <string>
#include <string_view>
#include <vector>

namespace {

struct CliOptions {
    std::size_t size{1 << 20};  // 1M floats (~4 MiB)
    std::size_t warmup{3};
    std::size_t repeats{10};
    std::optional<std::string> json_out;
};

std::optional<std::size_t> parse_size(std::string_view sv) {
    std::size_t val = 0;
    const auto* begin = sv.data();
    const auto* end = sv.data() + sv.size();
    auto [ptr, ec] = std::from_chars(begin, end, val);
    if (ec != std::errc{} || ptr != end) {
        return std::nullopt;
    }
    return val;
}

std::optional<CliOptions> parse_args(int argc, char** argv) {
    CliOptions opts;
    for (int i = 1; i < argc; ++i) {
        const std::string_view arg(argv[i]);
        if (arg == "--size" && i + 1 < argc) {
            auto parsed = parse_size(argv[++i]);
            if (!parsed) return std::nullopt;
            opts.size = *parsed;
        } else if (arg == "--warmup" && i + 1 < argc) {
            auto parsed = parse_size(argv[++i]);
            if (!parsed) return std::nullopt;
            opts.warmup = *parsed;
        } else if (arg == "--repeats" && i + 1 < argc) {
            auto parsed = parse_size(argv[++i]);
            if (!parsed) return std::nullopt;
            opts.repeats = *parsed;
        } else if (arg == "--json-out" && i + 1 < argc) {
            opts.json_out = std::string(argv[++i]);
        } else {
            std::cerr << "Unknown or incomplete argument: " << arg << "\n";
            return std::nullopt;
        }
    }
    return opts;
}

}  // namespace

int main(int argc, char** argv) {
    const auto opts = parse_args(argc, argv);
    if (!opts) {
        std::cerr << "Usage: bench_smoke [--size N] [--warmup W] [--repeats R] [--json-out PATH]\n";
        return 1;
    }

    std::vector<float> data(opts->size, 0.0f);
    lab::smoke::fill_sequence(data, 0.25f);
    const double expected_sum = lab::smoke::sum_array(data);

    const lab::bench::BenchmarkConfig null_cfg{
        .name = "cpp_null_load",
        .dtype = "none",
        .size = 0,
        .warmup_runs = opts->warmup,
        .measured_runs = opts->repeats,
    };
    const auto null_res = lab::bench::run_benchmark(null_cfg, []() -> double {
        return 1.0;
    });

    const std::span<const float> view(data);
    const lab::bench::BenchmarkConfig sum_cfg{
        .name = "cpp_min_array_sum",
        .dtype = "float32",
        .size = opts->size,
        .warmup_runs = opts->warmup,
        .measured_runs = opts->repeats,
    };
    const auto sum_res = lab::bench::run_benchmark(sum_cfg, [view]() -> double {
        return lab::smoke::sum_array(view);
    });

    // Correctness check before reporting performance
    if (sum_res.checksum != expected_sum) {
        std::cerr << "Checksum mismatch: got " << sum_res.checksum
                  << ", expected " << expected_sum << "\n";
        return 2;
    }

    const std::vector<lab::bench::BenchmarkResult> all_results{null_res, sum_res};
    const std::string json_payload = lab::bench::to_json(all_results);

    if (opts->json_out) {
        std::ofstream out(*opts->json_out);
        if (!out) {
            std::cerr << "Failed to open output file: " << *opts->json_out << "\n";
            return 3;
        }
        out << json_payload;
    }

    std::cout << json_payload;
    return 0;
}
