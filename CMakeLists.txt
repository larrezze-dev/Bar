cmake_minimum_required(VERSION 3.28)

project(Bar
    VERSION 0.0.1
    DESCRIPTION "Structural analysis and design of frame and truss structures"
    LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# All executables and DLLs in one folder so tests and the app find their dependencies.
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin)
set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin)

option(BAR_BUILD_GUI "Build the Qt application" ON)
option(BAR_BUILD_TESTS "Build unit tests" ON)
option(BAR_WARNINGS_AS_ERRORS "Treat compiler warnings as errors" ON)

include(cmake/BarCompilerOptions.cmake)

add_subdirectory(src)

if(BAR_BUILD_TESTS)
    enable_testing()
    add_subdirectory(tests/unit)
endif()
