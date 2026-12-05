# bar_core: foundation library (no Qt). Units, ids, events, undo/redo will live here (P1).
configure_file(version.hpp.in ${CMAKE_CURRENT_BINARY_DIR}/generated/bar/core/version.hpp @ONLY)

add_library(bar_core STATIC
    version.cpp
)
add_library(bar::core ALIAS bar_core)

target_include_directories(bar_core PUBLIC
    ${CMAKE_CURRENT_SOURCE_DIR}/include
    ${CMAKE_CURRENT_BINARY_DIR}/generated)

bar_set_target_options(bar_core)
