# mw2012 - ReXGlue Recompiled Project
#
# The SDK package provides rexglue_project and the rexglue_setup_* functions.

cmake_minimum_required(VERSION 3.25)
project(mw2012 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

if (REXSDK_DIR)
  add_subdirectory("${REXSDK_DIR}" rexglue-sdk)
else ()
  find_package(rexglue 0.14.0 REQUIRED CONFIG)
endif ()
rexglue_project(mw2012 OUTPUT_DIR generated/default)

# Host sources. src/main.cpp stays on the executable.
set(MW2012_HOST_SOURCES src/mw2012_hooks.cpp)

# OBJECT and never STATIC, an archive drops the REX_EXPORT symbols.
add_library(mw2012_common OBJECT ${MW2012_HOST_SOURCES})
rexglue_setup_host_library(mw2012_common)

if (WIN32)
  add_executable(mw2012 WIN32 src/main.cpp)
else ()
  add_executable(mw2012 src/main.cpp)
endif ()

rexglue_setup_target(mw2012)
target_link_libraries(mw2012 PRIVATE mw2012_common)

# Use the generated registration table instead of a single very large function.
if(TARGET mw2012_HAWAII_XEX)
  get_target_property(hawaii_sources mw2012_HAWAII_XEX SOURCES)
  list(FILTER hawaii_sources EXCLUDE REGEX "/mw2012_register[.]cpp$")
  set_property(TARGET mw2012_HAWAII_XEX PROPERTY SOURCES "${hawaii_sources}")
  target_sources(mw2012_HAWAII_XEX PRIVATE native/register_hawaii.cpp)
endif()

option(MW_QA "Enable local integration test controls and Metal frame capture" OFF)
if(MW_QA)
  enable_language(OBJCXX)
  target_sources(mw2012 PRIVATE native/qa.cpp native/capture.mm)
  target_compile_definitions(mw2012 PRIVATE MW_QA=1)
  set_source_files_properties(native/capture.mm PROPERTIES COMPILE_OPTIONS "-fobjc-arc")
  set_target_properties(mw2012 PROPERTIES OBJCXX_STANDARD 23)
  target_link_libraries(mw2012 PRIVATE "-framework Metal" "-framework Foundation" "-framework CoreGraphics" "-framework QuartzCore" "-framework ImageIO")
endif()
