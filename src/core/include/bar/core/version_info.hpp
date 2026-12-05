#pragma once

#include <string>

namespace bar::core {

struct Version {
    int major = 0;
    int minor = 0;
    int patch = 0;
};

// Version of the Bar build (from CMake project version).
[[nodiscard]] Version version() noexcept;

// "Bar 0.0.1" style string for title bars, reports and file headers.
[[nodiscard]] std::string version_string();

}  // namespace bar::core
