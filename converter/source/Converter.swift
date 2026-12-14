import AppKit
import Foundation

func backend(_ args:[String]) -> Process {
    let p=Process()
    p.executableURL=URL(fileURLWithPath:"/usr/bin/python3")
    p.arguments=["-B",Bundle.main.resourceURL!.appendingPathComponent("convert.py").path]+args
    p.currentDirectoryURL=Bundle.main.resourceURL!
    return p
}
// The exact conversion backend also supports automated clean-install testing.
if CommandLine.arguments.dropFirst().first == "--convert" {
    let p=backend(Array(CommandLine.arguments.dropFirst(2)))
    do {try p.run();p.waitUntilExit();exit(p.terminationStatus)}
    catch {fputs("\(error)\n",stderr);exit(1)}
}
final class Controller: NSObject, NSApplicationDelegate {
    var window:NSWindow!
    var iso:URL?
    var destination:URL?
    var driver:URL?
    var sdk:URL?
    var generated:URL?
    var process:Process?
    var logHandle:FileHandle?
    let isoLabel=NSTextField(labelWithString:"尚未选择 ISO / No disc selected")
    let destLabel=NSTextField(labelWithString:"尚未选择输出目录 / No destination selected")
    let lang=NSPopUpButton()
    let state=NSTextField(labelWithString:"准备就绪 · Ready")
    let progress=NSProgressIndicator()
    let start=NSButton(title:"一键转换 / Convert",target:nil,action:nil)
    let play=NSButton(title:"启动游戏 / Play",target:nil,action:nil)
    let reveal=NSButton(title:"打开输出目录 / Show in Finder",target:nil,action:nil)
    let log=NSTextView()
    var selectISO:NSButton!
    var selectDest:NSButton!
    var selectDriver:NSButton!
    var selectSDK:NSButton!
    let driverLabel=NSTextField(labelWithString:"")
    let sdkLabel=NSTextField(labelWithString:"")
    let interfaceLang=NSPopUpButton()
    let gameLanguageLabel=NSTextField(labelWithString:"")
    let instructions=NSTextField(wrappingLabelWithString:"")
    let interfaceLabel=NSTextField(labelWithString:"")
    var english = false
    var phase = "ready"
    func L(_ zh:String,_ en:String)->String {english ? en : zh}
    @objc func switchLanguage(){
        english = interfaceLang.indexOfSelectedItem == 1
        UserDefaults.standard.set(english ? "en":"zh",forKey:"InterfaceLanguage")
        localize()
    }
    func localize(){
        instructions.stringValue=L("导入合法取得的原版 ISO、SDK ZIP 与匹配 Metal 驱动。需要 macOS 15+、Apple Command Line Tools、CMake 与 Ninja。","Import your own lawful ISO, matching SDK ZIP and Metal driver. Requires macOS 15+, Apple Command Line Tools, CMake and Ninja.")
        interfaceLabel.stringValue=L("界面语言","Interface")
        gameLanguageLabel.stringValue=L("游戏语言","Game language")
        selectISO.title=L("1. 选择 ISO…","1. Choose ISO…")
        selectDriver.title=L("2. 导入 Metal 驱动…","2. Import Metal driver…")
        selectSDK.title=L("3. 导入 ReXGlue SDK ZIP…","3. Import ReXGlue SDK ZIP…")
        selectDest.title=L("4. 选择输出位置…","4. Choose destination…")
        driverLabel.stringValue=driver?.path ?? L("未选择驱动（不随工具提供）","No driver selected (not included)")
        sdkLabel.stringValue=sdk?.path ?? L("未选择 SDK ZIP","No SDK ZIP selected")
        isoLabel.stringValue=iso?.path ?? L("尚未选择 ISO","No disc selected")
        destLabel.stringValue=destination?.path ?? L("尚未选择输出目录","No destination selected")
        start.title=L("一键转换","Convert")
        play.title=L("启动游戏","Play")
        reveal.title=L("在 Finder 中显示","Show in Finder")
        switch phase {
        case "working": state.stringValue=L("转换中…","Converting…")
        case "complete": state.stringValue=L("转换完成","Ready to play")
        case "error": state.stringValue=L("转换失败 · 请查看日志","Conversion failed · See log")
        default: state.stringValue=L("准备就绪","Ready")
        }
    }
    func applicationDidFinishLaunching(_ notification:Notification) {
        window=NSWindow(contentRect:NSRect(x:0,y:0,width:740,height:820),styleMask:[.titled,.closable,.miniaturizable,.resizable],backing:.buffered,defer:false)
        window.title="NFSMW2012 · Metal Converter v0.1.0-alpha R3"
        let forced=CommandLine.arguments.dropFirst().first
        english = forced == "--english" || (forced != "--chinese" && (UserDefaults.standard.string(forKey:"InterfaceLanguage") ?? (Locale.preferredLanguages.first?.hasPrefix("zh")==true ? "zh":"en"))=="en")
        window.minSize=NSSize(width:680,height:760)
        let content=NSView();window.contentView=content
        let stack=NSStackView();stack.orientation = .vertical;stack.alignment = .leading;stack.spacing=13
        stack.translatesAutoresizingMaskIntoConstraints=false;content.addSubview(stack)
        NSLayoutConstraint.activate([stack.leadingAnchor.constraint(equalTo:content.leadingAnchor,constant:26),stack.trailingAnchor.constraint(equalTo:content.trailingAnchor,constant:-26),stack.topAnchor.constraint(equalTo:content.topAnchor,constant:24),stack.bottomAnchor.constraint(equalTo:content.bottomAnchor,constant:-24)])
        func add(_ view:NSView,fill:Bool=true){stack.addArrangedSubview(view);if fill{view.widthAnchor.constraint(equalTo:stack.widthAnchor).isActive=true}}
        func label(_ s:String,_ size:CGFloat,_ bold:Bool=false)->NSTextField{let l=NSTextField(wrappingLabelWithString:s);l.font=bold ? .boldSystemFont(ofSize:size) : .systemFont(ofSize:size);return l}
        add(label("MOST WANTED 2012",27,true))
        let sub=label("Apple Silicon  ·  ARM64  ·  Native Metal",15,true);sub.textColor = .secondaryLabelColor;add(sub)
        instructions.font = .systemFont(ofSize:13)
        add(instructions)
        let separator=NSBox();separator.boxType = .separator;add(separator)
        let ui=NSStackView();ui.orientation = .horizontal;ui.spacing=10
        interfaceLabel.font = .boldSystemFont(ofSize:13)
        interfaceLang.addItems(withTitles:["简体中文","English"])
        interfaceLang.selectItem(at:english ? 1:0);interfaceLang.target=self;interfaceLang.action=#selector(switchLanguage)
        ui.addArrangedSubview(interfaceLabel);ui.addArrangedSubview(interfaceLang);ui.addArrangedSubview(NSView());add(ui)
        selectISO=NSButton(title:"1. 选择 ISO / Choose ISO…",target:self,action:#selector(pickISO));add(selectISO)
        isoLabel.lineBreakMode = .byTruncatingMiddle;isoLabel.textColor = .secondaryLabelColor;add(isoLabel)
        selectDriver=NSButton(title:"Import Metal driver",target:self,action:#selector(pickDriver));add(selectDriver)
        driverLabel.lineBreakMode = .byTruncatingMiddle;driverLabel.textColor = .secondaryLabelColor;add(driverLabel)
        selectSDK=NSButton(title:"Import SDK ZIP",target:self,action:#selector(pickSDK));add(selectSDK)
        sdkLabel.lineBreakMode = .byTruncatingMiddle;sdkLabel.textColor = .secondaryLabelColor;add(sdkLabel)
        selectDest=NSButton(title:"2. 选择输出位置 / Destination…",target:self,action:#selector(pickDest));add(selectDest)
        destLabel.lineBreakMode = .byTruncatingMiddle;destLabel.textColor = .secondaryLabelColor;add(destLabel)
        let row=NSStackView();row.orientation = .horizontal;row.spacing=10
        gameLanguageLabel.font = .boldSystemFont(ofSize:13);row.addArrangedSubview(gameLanguageLabel);lang.addItems(withTitles:["繁體中文","English"]);row.addArrangedSubview(lang);row.addArrangedSubview(NSView())
        add(row)
        start.target=self;start.action=#selector(convert);start.bezelStyle = .rounded;start.keyEquivalent="\r";start.isEnabled=false;add(start)
        progress.style = .bar;progress.isIndeterminate=true;progress.isDisplayedWhenStopped=false;add(progress)
        state.font = .systemFont(ofSize:12,weight:.medium);add(state)
        let scroll=NSScrollView();scroll.hasVerticalScroller=true;scroll.borderType = .bezelBorder
        log.isEditable=false;log.font = .monospacedSystemFont(ofSize:10,weight:.regular);log.isVerticallyResizable=true;log.autoresizingMask=[.width];scroll.documentView=log
        scroll.heightAnchor.constraint(greaterThanOrEqualToConstant:120).isActive=true;add(scroll)
        let actions=NSStackView();actions.orientation = .horizontal;actions.spacing=10
        play.target=self;play.action=#selector(launchGame);reveal.target=self;reveal.action=#selector(showOutput);play.isEnabled=false;reveal.isEnabled=false
        actions.addArrangedSubview(play);actions.addArrangedSubview(reveal);add(actions)
        lang.selectItem(at:english ? 1:0)
        localize()
        window.center();window.makeKeyAndOrderFront(nil);NSApp.activate(ignoringOtherApps:true)
    }
    func applicationShouldTerminateAfterLastWindowClosed(_ sender:NSApplication)->Bool {process == nil}
    func applicationShouldTerminate(_ sender:NSApplication)->NSApplication.TerminateReply {
        if process != nil {let a=NSAlert();a.messageText=L("转换仍在进行","Conversion in progress");a.informativeText=L("请在完成后退出。","Please wait until the conversion finishes.");a.runModal();return .terminateCancel}
        return .terminateNow
    }
    @objc func pickISO(){let p=NSOpenPanel();p.canChooseDirectories=false;p.canChooseFiles=true;p.allowsMultipleSelection=false;p.message=L("请选择自己拥有的 Xbox 360 ISO","Choose your own Xbox 360 ISO");if p.runModal() == .OK {iso=p.url;isoLabel.stringValue=iso!.path;refresh()}}
    @objc func pickDest(){let p=NSOpenPanel();p.canChooseDirectories=true;p.canChooseFiles=false;p.canCreateDirectories=true;p.message=L("请选择输出目录","Choose the output folder");if p.runModal() == .OK{destination=p.url;destLabel.stringValue=destination!.path;refresh()}}
    @objc func pickDriver(){let p=NSOpenPanel();p.canChooseDirectories=false;p.canChooseFiles=true;p.allowsMultipleSelection=false;p.message=L("选择合法取得的匹配 Metal 驱动","Choose your lawfully obtained compatible Metal driver");if p.runModal() == .OK{driver=p.url;localize();refresh()}}
    @objc func pickSDK(){let p=NSOpenPanel();p.canChooseDirectories=false;p.canChooseFiles=true;p.allowsMultipleSelection=false;p.message=L("选择官方 ReXGlue SDK 0.14.0 mac-arm64 ZIP","Choose official ReXGlue SDK 0.14.0 mac-arm64 ZIP");if p.runModal() == .OK{sdk=p.url;localize();refresh()}}
    func refresh(){start.isEnabled=iso != nil && driver != nil && sdk != nil && destination != nil && process == nil}
    func append(_ s:String){log.textStorage?.append(NSAttributedString(string:s,attributes:[.font:NSFont.monospacedSystemFont(ofSize:10,weight:.regular)]));log.scrollToEndOfDocument(nil)}
    @objc func convert(){
        guard let iso=iso,let driver=driver,let sdk=sdk,let dir=destination,process==nil else{return}
        let formatter=DateFormatter();formatter.dateFormat="yyyyMMdd-HHmmss"
        let stem="NFSMW2012-Alpha-"+formatter.string(from:Date())
        let out=dir.appendingPathComponent(stem,isDirectory:true)
        generated=nil;play.isEnabled=false;reveal.isEnabled=false
        let p=backend(["--iso",iso.path,"--driver",driver.path,"--sdk-zip",sdk.path,"--output",out.path,"--language",lang.indexOfSelectedItem==0 ? "tc":"en"])
        let logfile=dir.appendingPathComponent(stem+".log")
        FileManager.default.createFile(atPath:logfile.path,contents:nil);logHandle=try? FileHandle(forWritingTo:logfile)
        let pipe=Pipe();p.standardOutput=pipe;p.standardError=pipe
        log.string="";phase="working";localize();progress.startAnimation(nil);start.isEnabled=false;selectISO.isEnabled=false;selectDest.isEnabled=false;selectDriver.isEnabled=false;selectSDK.isEnabled=false;lang.isEnabled=false;process=p
        pipe.fileHandleForReading.readabilityHandler={ [weak self] handle in
            let data=handle.availableData;if data.isEmpty{handle.readabilityHandler=nil;return}
            self?.logHandle?.write(data)
            let s=String(decoding:data,as:UTF8.self);DispatchQueue.main.async{self?.append(s)}
        }
        p.terminationHandler={ [weak self] task in DispatchQueue.main.async{
            guard let self=self else{return};pipe.fileHandleForReading.readabilityHandler=nil
            self.logHandle?.closeFile();self.logHandle=nil;self.process=nil;self.progress.stopAnimation(nil);self.selectISO.isEnabled=true;self.selectDest.isEnabled=true;self.selectDriver.isEnabled=true;self.selectSDK.isEnabled=true;self.lang.isEnabled=true
            let app=out.appendingPathComponent("NFSMW2012 Metal.app")
            if task.terminationStatus==0 && FileManager.default.fileExists(atPath:app.path){self.generated=app;self.phase="complete";self.localize();self.play.isEnabled=true;self.reveal.isEnabled=true;self.append(self.L("\n游戏已就绪。\n","\nGame is ready.\n"))}
            else{self.phase="error";self.localize();self.append(self.L("\n请检查 ISO 或安装 Apple Command Line Tools（xcode-select --install）。\n日志：","\nCheck the ISO and Apple Command Line Tools (xcode-select --install).\nLog: ")+logfile.path+"\n")}
            self.refresh()
        }}
        do{try p.run()}catch{process=nil;progress.stopAnimation(nil);phase="error";localize();append("\(error)\n");selectISO.isEnabled=true;selectDest.isEnabled=true;selectDriver.isEnabled=true;selectSDK.isEnabled=true;lang.isEnabled=true;refresh()}
    }
    @objc func launchGame(){if let u=generated{NSWorkspace.shared.open(u)}}
    @objc func showOutput(){if let u=generated{NSWorkspace.shared.activateFileViewerSelecting([u])}}
}
let app=NSApplication.shared
let delegate=Controller();app.delegate=delegate;app.setActivationPolicy(.regular);app.run()
