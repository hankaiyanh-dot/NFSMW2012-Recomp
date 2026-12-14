// Criterion MW2012, 45410961. Retain the standard title lifecycle.
#include <rex/app/title_app.h>
#include <rex/filesystem/file_system.h>
#include "generated/default/mw2012_init.h"
#ifdef MW_QA
#include "native/qa.h"
#endif

class Mw2012App : public rex::app::TitleApp {
 public:
  Mw2012App() : TitleApp("mw2012", kPPCImageConfig) {}
 protected:
  rex::Result<void> OnTitleLaunch(rex::kernel::TitleRuntime& title) override {
    // MW links cache: to \Device\cache1. ReXGlue mounts the actual memory
    // partitions under Harddisk0. Preserve the title's own formatting and IO.
    auto& vfs = title.GetFileSystem();
    for (const char* n : {"0","1"}) {
      const auto alias = std::string("\\Device\\cache") + n;
      if (!vfs.FindLink(alias)) {
        auto linked = vfs.Link(alias, std::string("\\Device\\Harddisk0\\Cache") + n);
        if (!linked) return linked;
      }
    }
#ifdef MW_QA
    mwqa::start();
#endif
    return TitleApp::OnTitleLaunch(title);
  }
#ifdef MW_QA
  void OnRun() override {
    if (!mwqa::enabled()) return TitleApp::OnRun();
    while (RunFrame()) mwqa::tick(GetInput());
  }
#endif
};

REX_TITLE_APP(Mw2012App)
