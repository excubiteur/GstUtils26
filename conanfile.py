from conan import ConanFile
from conan.tools.build import can_run, check_min_cppstd
from conan.tools.cmake import CMake, CMakeDeps, CMakeToolchain, cmake_layout


class GstUtils26Recipe(ConanFile):
    name = "gstutils26"
    version = "0.1.0"
    description = "C++26 modules for writing GStreamer elements and plugins."
    license = "Unlicense"
    author = "Frederick Koh"
    url = "https://github.com/excubiteur/GstUtils26"
    package_type = "static-library"
    settings = "os", "compiler", "build_type", "arch"
    options = {"fPIC": [True, False]}
    default_options = {
        "fPIC": True,
    }
    exports_sources = "CMakeLists.txt", "cmake/*", "src/*", "examples/*", "include/*", "test/*", "LICENSE"

    def validate(self):
        check_min_cppstd(self, 26)

    def requirements(self):
        self.requires("metautils26/0.1.0", transitive_headers=True, transitive_libs=True)
        self.requires("bourgeoisie26/0.1.0", transitive_headers=True, transitive_libs=True)

    def layout(self):
        cmake_layout(self)

    def _tests(self):
        return not self.conf.get("tools.build:skip_test", default=False, check_type=bool)

    def generate(self):
        CMakeDeps(self).generate()
        # C++ modules need Ninja; CMake's Makefile generators cannot build them.
        tc = CMakeToolchain(self, generator="Ninja")
        tc.cache_variables["GSTUTILS26_BUILD_EXAMPLES"] = self._tests()
        tc.generate()

    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()
        if self._tests() and can_run(self):
            cmake.ctest(cli_args=["--output-on-failure"])

    def package(self):
        CMake(self).install()

    def package_info(self):
        # Module interfaces need the CMake config that CMake itself exports;
        # CMakeDeps cannot describe them.
        self.cpp_info.set_property("cmake_find_mode", "none")
        self.cpp_info.builddirs = ["lib/cmake/GstUtils26"]
