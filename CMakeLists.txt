cmake_minimum_required(VERSION 4.5)
project(GstUtils26 VERSION 0.1.0 LANGUAGES CXX)

# CMake fails to detect libstdc++ on some setups and then disables import std.
execute_process(
    COMMAND ${CMAKE_CXX_COMPILER} -print-file-name=libstdc++.modules.json
    OUTPUT_VARIABLE CMAKE_CXX_STDLIB_MODULES_JSON
    OUTPUT_STRIP_TRAILING_WHITESPACE)
set(CMAKE_CXX_COMPILER_IMPORT_STD_ERROR_MESSAGE "")

set(CMAKE_CXX_STANDARD 26)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
set(CMAKE_CXX_SCAN_FOR_MODULES ON)
set(CMAKE_CXX_MODULE_STD ON)   # needs Ninja
if(NOT DEFINED CMAKE_POSITION_INDEPENDENT_CODE)
    set(CMAKE_POSITION_INDEPENDENT_CODE ON)
endif()
add_compile_options(-freflection)

option(GSTUTILS26_BUILD_EXAMPLES "Build the examples and tests" ${PROJECT_IS_TOP_LEVEL})
include(GNUInstallDirs)
include(CMakePackageConfigHelpers)

find_package(MetaUtils26 0.1 CONFIG REQUIRED)
find_package(Bourgeoisie26 0.1 CONFIG REQUIRED)
find_package(PkgConfig REQUIRED)
pkg_check_modules(GSTREAMER REQUIRED IMPORTED_TARGET
    gstreamer-1.0
    gstreamer-base-1.0
    gstreamer-controller-1.0)

add_library(GstUtils26 STATIC)
add_library(GstUtils26::GstUtils26 ALIAS GstUtils26)
set_target_properties(GstUtils26 PROPERTIES EXPORT_NAME GstUtils26)
target_sources(GstUtils26 PUBLIC
    FILE_SET CXX_MODULES BASE_DIRS src FILES
        src/Caps.cppm
        src/EnumType.cppm
        src/GstUtils26.cppm
        src/Guard.cppm
        src/Plugin.cppm
        src/PropDesc.cppm
        src/Text.cppm
        src/TransformBase.cppm
        src/TransformCommon.cppm
        src/TransformConcepts.cppm
        src/TransformWrapper.cppm
        src/Value.cppm)
target_include_directories(GstUtils26 PUBLIC
    $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
    $<INSTALL_INTERFACE:${CMAKE_INSTALL_INCLUDEDIR}>)
target_compile_features(GstUtils26 PUBLIC cxx_std_26)
target_compile_options(GstUtils26 PUBLIC -freflection)
target_link_libraries(GstUtils26 PUBLIC MetaUtils26::MetaUtils26
    Bourgeoisie26::Bourgeoisie26 PkgConfig::GSTREAMER)

include(cmake/GstUtils26Plugin.cmake)

if(GSTUTILS26_BUILD_EXAMPLES)
    enable_testing()
    add_gstutils26_plugin(GstPluginExample plugin examples/GstPluginExample.cpp)
    target_compile_definitions(GstPluginExample PRIVATE
        PACKAGE="gst-plugin-example"
        PACKAGE_VERSION="1.0.0"
        GST_PACKAGE_NAME="GStreamer Plugin Example"
        GST_PACKAGE_ORIGIN="https://example.com")

    add_executable(GstPluginTest examples/GstPluginTest.cpp)
    target_link_libraries(GstPluginTest PRIVATE GstUtils26)
    add_test(NAME GstPluginTest COMMAND GstPluginTest)

    add_executable(GuardTests test/GuardTests.cpp)
    target_link_libraries(GuardTests PRIVATE GstUtils26)
    add_test(NAME Guard COMMAND GuardTests)
endif()

install(TARGETS GstUtils26 EXPORT GstUtils26Targets
    ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR}
    FILE_SET CXX_MODULES DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}/GstUtils26/modules)
install(DIRECTORY include/ DESTINATION ${CMAKE_INSTALL_INCLUDEDIR})
install(FILES cmake/GstUtils26Plugin.cmake
    DESTINATION ${CMAKE_INSTALL_LIBDIR}/cmake/GstUtils26)

set(config_dir ${CMAKE_INSTALL_LIBDIR}/cmake/GstUtils26)
install(EXPORT GstUtils26Targets NAMESPACE GstUtils26::
    DESTINATION ${config_dir} CXX_MODULES_DIRECTORY modules)
configure_package_config_file(cmake/GstUtils26Config.cmake.in
    ${CMAKE_CURRENT_BINARY_DIR}/GstUtils26Config.cmake INSTALL_DESTINATION ${config_dir})
write_basic_package_version_file(GstUtils26ConfigVersion.cmake COMPATIBILITY SameMinorVersion)
install(FILES ${CMAKE_CURRENT_BINARY_DIR}/GstUtils26Config.cmake
    ${CMAKE_CURRENT_BINARY_DIR}/GstUtils26ConfigVersion.cmake
    DESTINATION ${config_dir})
install(FILES LICENSE DESTINATION licenses)
