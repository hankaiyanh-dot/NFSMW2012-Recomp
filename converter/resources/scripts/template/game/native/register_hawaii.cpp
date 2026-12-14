// The generated DLL registration function expands >55k virtual calls.
// Its records equal mw2012_init.cpp's (address, host) table in the same order.
// Keep the two ReXGlue module entry points and iterate that table instead.
#include "mw2012_init.h"
#include <rex/kernel/function_dispatcher.h>
#include <rex/kernel/module.h>
extern "C" __attribute__((visibility("default")))
void ReXRegisterModule(rex::kernel::IFunctionRegistrar* registrar) {
  for (auto *mapping = kPPCFuncMappings; mapping->host; ++mapping)
    registrar->SetFunction(static_cast<uint32_t>(mapping->address), mapping->host);
}
extern "C" __attribute__((visibility("default")))
const rex::ppc::PPCImage* ReXGetModuleImage() {
  return &kPPCImageConfig;
}
