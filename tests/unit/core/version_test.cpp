#include <gtest/gtest.h>

#include "bar/core/version.hpp"
#include "bar/core/version_info.hpp"

namespace {

TEST(Version, MatchesBuildConstants) {
    const auto v = bar::core::version();
    EXPECT_EQ(v.major, bar::core::build::kVersionMajor);
    EXPECT_EQ(v.minor, bar::core::build::kVersionMinor);
    EXPECT_EQ(v.patch, bar::core::build::kVersionPatch);
}

TEST(Version, StringStartsWithProductName) {
    EXPECT_EQ(bar::core::version_string().rfind("Bar ", 0), 0U);
}

}  // namespace
