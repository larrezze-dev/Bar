find_package(GTest CONFIG REQUIRED)
include(GoogleTest)

add_executable(bar_unit_tests
    core/version_test.cpp
)
target_link_libraries(bar_unit_tests PRIVATE bar::core GTest::gtest_main)
bar_set_target_options(bar_unit_tests)

gtest_discover_tests(bar_unit_tests DISCOVERY_MODE PRE_TEST)
