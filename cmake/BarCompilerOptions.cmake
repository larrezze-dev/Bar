# Common compile settings for every Bar target: call bar_set_target_options(<target>).
function(bar_set_target_options target)
    if(MSVC)
        target_compile_options(${target} PRIVATE
            /W4 /permissive- /utf-8 /Zc:__cplusplus /Zc:preprocessor /EHsc /MP
            $<$<BOOL:${BAR_WARNINGS_AS_ERRORS}>:/WX>)
        target_compile_definitions(${target} PRIVATE NOMINMAX WIN32_LEAN_AND_MEAN _USE_MATH_DEFINES)
    else()
        target_compile_options(${target} PRIVATE
            -Wall -Wextra -Wpedantic -Wshadow -Wconversion
            $<$<BOOL:${BAR_WARNINGS_AS_ERRORS}>:-Werror>)
    endif()
endfunction()
