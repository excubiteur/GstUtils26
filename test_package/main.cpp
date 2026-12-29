#include <gst/gst.h>

import std;
import GstUtils26;

int main() {
  using namespace GstUtils26;
  std::println("{}", std::string_view{
      RawVideoCaps<MemoryFeature::SystemMemory, VideoFormat::NV12>});
}
