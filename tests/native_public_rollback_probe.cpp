#define _WIN32_WINNT 0x0A00
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <string>
#include <iostream>
static bool failRestoreCopy=false;
static BOOL WINAPI ProbeCopyFileW(LPCWSTR from,LPCWSTR to,BOOL exclusive) {
 if(failRestoreCopy&&std::wstring(to).find(L".coop-restore-pending.")!=std::wstring::npos){SetLastError(ERROR_ACCESS_DENIED);return FALSE;}
 return ::CopyFileW(from,to,exclusive);
}
#define CopyFileW ProbeCopyFileW
#include "../installer/installer.cpp"
int wmain(int argc,wchar_t** argv) {
 if(argc!=3 && argc!=4)return 2;
 if(argc==4 && std::wstring(argv[3])==L"de")g_ui=L_DE;
 try {
  std::wstring action=argv[1],root=argv[2];
  if(action==L"record" || action==L"record-repair" || action==L"record-with-receipt") {
   g_changes.clear();g_transactionActive=true;
   const std::string contents = action==L"record" ? "installed:" : "repaired:";
   for(auto relative:{"ddraw.dll","Main/zzzz_coop_triggers.pk3","Main/config.cfg","Main/save/autosave/progress.svg","coop/new-runtime.txt"}) {
    auto path=suite::Resolve(root,relative);RememberFile(path);suite::Write(path,contents+relative);
   }
   if (action == L"record-with-receipt") {
    auto path = suite::Resolve(root, "coop/install.json");
    RememberFile(path);
    suite::Write(path, "{}");
   }
   g_transactionActive=false;SaveInstallJournal(root);std::cout<<"{\"ok\":true}\n";return 0;
  }
  if (action == L"rollback" || action == L"rollback-fail-mid") {
   failRestoreCopy = action == L"rollback-fail-mid";
   std::wstring error;
   const bool ok = RestoreInstallation(root, false, false, error);
   std::cout << suite::Canonical({{"ok", ok}, {"error", suite::Utf8(error)}}) << "\n";
   return ok ? 0 : 1;
  }
  if (action == L"uninstall-preview") {
   std::wstring error;
   const bool ok = RestoreInstallation(root, true, true, error);
   std::cout << suite::Canonical({{"ok", ok}, {"error", suite::Utf8(error)}}) << "\n";
   return ok ? 0 : 1;
  }
  return 2;
 } catch(const std::exception& e) {std::cout<<suite::Canonical({{"ok",false},{"error",e.what()}})<<"\n";return 1;}
}
