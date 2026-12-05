find_package(Qt6 CONFIG REQUIRED COMPONENTS Core Gui Widgets OpenGLWidgets)
qt_standard_project_setup()

qt_add_executable(Bar WIN32
    main.cpp
    main_window.cpp
    main_window.hpp
)

target_link_libraries(Bar PRIVATE bar::core Qt6::Core Qt6::Gui Qt6::Widgets Qt6::OpenGLWidgets)
bar_set_target_options(Bar)

# Qt loads platform/style plugins at runtime from <exe dir>/<plugin type>/. vcpkg's applocal step
# copies DLLs only, so deploy the plugins we need after every build (debug or release variant).
foreach(plugin_target IN ITEMS Qt6::QWindowsIntegrationPlugin Qt6::QModernWindowsStylePlugin)
    if(TARGET ${plugin_target})
        get_target_property(plugin_type ${plugin_target} QT_PLUGIN_TYPE)
        add_custom_command(TARGET Bar POST_BUILD
            COMMAND ${CMAKE_COMMAND} -E make_directory "$<TARGET_FILE_DIR:Bar>/${plugin_type}"
            COMMAND ${CMAKE_COMMAND} -E copy_if_different
                    "$<TARGET_FILE:${plugin_target}>" "$<TARGET_FILE_DIR:Bar>/${plugin_type}/"
            VERBATIM)
    endif()
endforeach()
