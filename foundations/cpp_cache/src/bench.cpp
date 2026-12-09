#include "lab/bench.hpp"

#include <algorithm>
#include <cmath>
#include <iomanip>
#include <numeric>
#include <sstream>
#include <stdexcept>

namespace lab::bench {

namespace {
volatile double g_checksum_sink = 0.0;

std::string json_escape(const std::string& input) {
    std::string out;
    out.reserve(input.size() + 8);
    for (char ch : input) {
        switch (ch) {
            case '"': out += "\\\""; break;
            case '\\': out += "\\\\"; break;
            case '\n': out += "\\n"; break;
            case '\r': out += "\\r"; break;
            case '\t': out += "\\t"; break;
            default: out += ch; break;
        }
    }
    return out;
}
}  // namespace

void observe_checksum(double value) {
    // Only called once per measured invocation outside the hot inner loop.
    g_checksum_sink = value;
}

BenchmarkStats compute_stats(std::vector<double> samples_ns) {
    if (samples_ns.empty()) {
        throw std::invalid_argument("samples_ns must not be empty");
    }

    std::sort(samples_ns.begin(), samples_ns.end());
    const std::size_t n = samples_ns.size();

    BenchmarkStats stats;
    stats.count = n;
    stats.min_ns = samples_ns.front();
    stats.max_ns = samples_ns.back();

    if (n % 2 == 1) {
        stats.median_ns = samples_ns[n / 2];
    } else {
        stats.median_ns = 0.5 * (samples_ns[n / 2 - 1] + samples_ns[n / 2]);
    }

    const double sum = std::accumulate(samples_ns.begin(), samples_ns.end(), 0.0);
    stats.mean_ns = sum / static_cast<double>(n);

    const std::size_t p95_idx = static_cast<std::size_t>(
        std::ceil(0.95 * static_cast<double>(n))) - 1;
    stats.p95_ns = samples_ns[std::min(p95_idx, n - 1)];

    double sq_diff_sum = 0.0;
    for (double x : samples_ns) {
        const double d = x - stats.mean_ns;
        sq_diff_sum += d * d;
    }
    stats.stddev_ns = (n > 1) ? std::sqrt(sq_diff_sum / static_cast<double>(n - 1)) : 0.0;

    return stats;
}

std::string detect_build_mode() {
#ifdef NDEBUG
    return "Release-or-RelWithDebInfo (NDEBUG)";
#else
    return "Debug";
#endif
}

std::string detect_compiler_info() {
#if defined(__clang__)
    return "Clang " + std::to_string(__clang_major__) + "." +
           std::to_string(__clang_minor__) + "." + std::to_string(__clang_patchlevel__);
#elif defined(__GNUC__)
    return "GCC " + std::to_string(__GNUC__) + "." +
           std::to_string(__GNUC_MINOR__) + "." + std::to_string(__GNUC_PATCHLEVEL__);
#else
    return "Unknown";
#endif
}

std::string to_json(const std::vector<BenchmarkResult>& results) {
    std::ostringstream oss;
    oss << std::setprecision(15);
    oss << "[\n";
    for (std::size_t i = 0; i < results.size(); ++i) {
        const auto& r = results[i];
        oss << "  {\n";
        oss << "    \"name\": \"" << json_escape(r.config.name) << "\",\n";
        oss << "    \"dtype\": \"" << json_escape(r.config.dtype) << "\",\n";
        oss << "    \"size\": " << r.config.size << ",\n";
        oss << "    \"warmup_runs\": " << r.config.warmup_runs << ",\n";
        oss << "    \"measured_runs\": " << r.config.measured_runs << ",\n";
        oss << "    \"build_mode\": \"" << json_escape(r.build_mode) << "\",\n";
        oss << "    \"compiler\": \"" << json_escape(r.compiler_info) << "\",\n";
        oss << "    \"checksum\": " << r.checksum << ",\n";
        oss << "    \"stats\": {\n";
        oss << "      \"count\": " << r.stats.count << ",\n";
        oss << "      \"min_ns\": " << r.stats.min_ns << ",\n";
        oss << "      \"median_ns\": " << r.stats.median_ns << ",\n";
        oss << "      \"mean_ns\": " << r.stats.mean_ns << ",\n";
        oss << "      \"p95_ns\": " << r.stats.p95_ns << ",\n";
        oss << "      \"max_ns\": " << r.stats.max_ns << ",\n";
        oss << "      \"stddev_ns\": " << r.stats.stddev_ns << "\n";
        oss << "    },\n";
        oss << "    \"samples_ns\": [";
        for (std::size_t j = 0; j < r.samples_ns.size(); ++j) {
            if (j > 0) oss << ", ";
            oss << r.samples_ns[j];
        }
        oss << "]\n";
        oss << "  }" << (i + 1 < results.size() ? "," : "") << "\n";
    }
    oss << "]\n";
    return oss.str();
}

}  // namespace lab::bench
