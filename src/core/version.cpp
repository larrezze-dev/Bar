#include "bar/core/version_info.hpp"

#include "bar/core/version.hpp"

namespace bar::core {

Version version() noexcept {
    return {build::kVersionMajor, build::kVersionMinor, build::kVersionPatch};
}

std::string version_string() {
    return std::string("Bar ") + build::kVersionString;
}

}  // namespace bar::core
