find_package(Qt6 CONFIG REQUIRED COMPONENTS Core Gui Widgets OpenGLWidgets)
qt_standard_project_setup()

qt_add_executable(Bar WIN32
    main.cpp
    main_window.cpp
    main_window.hpp
)

target_link_libraries(Bar PRIVATE bar::core Qt6::Core Qt6::Gui Qt6::Widgets Qt6::OpenGLWidgets)
bar_set_target_options(Bar)
