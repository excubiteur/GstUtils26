# GstUtils26

C++26 modules for writing GStreamer elements and plugins: properties, caps and transform elements described by annotations.

The DeepStream plugin example is in [DeepStreamExamples](https://github.com/excubiteur/DeepStreamExamples).

## Requirements

GCC 16.2 (`-freflection`, `import std`), CMake 4.5+, Ninja, Conan 2, pkg-config.
GStreamer 1.0 development packages (system install).
Needs `metautils26` and `bourgeoisie26`. Run `conan create` first in
[MetaUtils26](https://github.com/excubiteur/MetaUtils26),
[StringConverter26](https://github.com/excubiteur/StringConverter26) and
[Bourgeoisie26](https://github.com/excubiteur/Bourgeoisie26), in that order.
Conan resolves `stringconverter26` because Bourgeoisie26 lists it as a test requirement.

## Build

```sh
conan profile detect --exist-ok
conan create . -pr conan/profiles/gcc16 --build=missing   # package, run tests and test_package
conan build  . -pr conan/profiles/gcc16 --build=missing   # work inside this repo
```

Add `-c tools.build:skip_test=True` to leave the examples and tests out.
Edit the compiler paths in `conan/profiles/gcc16` if GCC is not in `/opt/gcc-16.2.0`.

## Use

```python
self.requires("gstutils26/0.1.0")
```

```cmake
set(CMAKE_CXX_MODULE_STD ON)
add_compile_options(-freflection)   # also applies to the std module
find_package(GstUtils26 CONFIG REQUIRED)
add_gstutils26_plugin(MyPlugin myplugin plugin.cpp)   # builds libgstmyplugin.so
```

## Memory features

`GstUtils26` only defines `MemoryFeature::SystemMemory`. For others, pass your own enumerator:

```cpp
enum class DeepStreamMemory { NVMM };
RawVideoCaps<DeepStreamMemory::NVMM, VideoFormat::NV12>   // video/x-raw(memory:NVMM), ...
```

## Examples

`GstPluginExample`: a plugin. `GstPluginTest`: every property kind, exercised through the GObject API.

Extracted from [CppUtils26](https://github.com/excubiteur/CppUtils26). Public domain (Unlicense).
