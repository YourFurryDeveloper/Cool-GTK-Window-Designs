import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, Gdk, Gio, Pango

class MyApp(Gtk.Application):
    def __init__(self):
        super().__init__(application_id="com.example.Gtk4App")

    def do_activate(self):
        windowTitle = "Cool McTech App :3"
        window = Gtk.ApplicationWindow(application=self)
        window.set_title(windowTitle)
        window.set_default_size(720, 480)
        window.set_name("main")
        
        header = Gtk.Overlay.new()
        header.set_name("header")
        window.set_titlebar(header)
        handleBox = Gtk.Box()
        handleBox.set_name("handle")
        handleBox.set_hexpand(True)
        handleBox.set_halign(Gtk.Align.END)
        header.set_child(handleBox)
        header.set_size_request(-1, 23)
        
        handle = Gtk.WindowHandle()
        handle.set_margin_start(30)
        handle.set_hexpand(True)
        handle.set_halign(Gtk.Align.END)
        handleBox.append(handle)
        
        titleBox = Gtk.Label()
        titleBox.set_text(windowTitle)
        titleBox.set_valign(Gtk.Align.CENTER)
        titleBox.set_halign(Gtk.Align.END)
        titleBox.set_name("titlebox")
        titleBox.set_hexpand(False)
        titleBox.add_css_class("headerContents")
        titleBox.set_margin_end(10)
        handle.set_child(titleBox)
        
        closeBtn = Gtk.Button()
        closeBtn.connect("clicked", lambda x: self.quit())
        closeBtn.set_valign(Gtk.Align.CENTER)
        closeBtn.set_vexpand(False)
        closeBtn.set_name("closeBtn")
        closeBtn.add_css_class("headerContents")
        closeBtn.add_css_class("windowBtn")
        
        minimizeBtn = Gtk.Button()
        minimizeBtn.connect("clicked", lambda x: window.minimize())
        minimizeBtn.set_valign(Gtk.Align.CENTER)
        minimizeBtn.set_vexpand(False)
        minimizeBtn.set_name("minimizeBtn")
        minimizeBtn.add_css_class("headerContents")
        minimizeBtn.add_css_class("windowBtn")
        
        maximizeBtn = Gtk.Button()
        maximizeBtn.connect("clicked", lambda x: self.toggle_maximize(window))
        maximizeBtn.set_valign(Gtk.Align.CENTER)
        maximizeBtn.set_vexpand(False)
        maximizeBtn.set_name("maximizeBtn")
        maximizeBtn.add_css_class("headerContents")
        maximizeBtn.add_css_class("windowBtn")
        
        handleBox.append(maximizeBtn)
        handleBox.append(minimizeBtn)
        handleBox.append(closeBtn)
        
        css = b"""
        window.csd, window {
            border-radius: 10px;
            border-top-right-radius: 7px;
            border: none;
            background-color: transparent;
        }
        
        .window-frame, .window-frame:backdrop {
            box-shadow: none;
            border-style: none;
            border: none;
            margin: 0;
        }
        
        #header {
            background-color: transparent;
            border: none;
            min-height: 23px;
        }
        
        #handle, windowHandle {
            transform-origin: bottom right;
            transform: skew(-50deg, 0deg);
            border-top: 2px solid white;
            border-left: 2px solid white;
            border-right: 2px solid white;
        }
        
        .headerContents {
            transform-origin: bottom right;
            transform: skew(50deg, 0deg);
        }
        
        #handle {
            background-color: white;
        }
        
        .windowBtn {
            border-radius: 40%;
            min-width: 2px;
            min-height: 11px;
            outline: none;
            margin-left: 5px;
            
            transition: border-radius 0.2s, filter 0.1s;
        }
        
        .windowBtn:hover {
            border-radius: 30%;
            filter: blur(2px);
        }
        
        #closeBtn {
            background-color: #d42c20;
        }
        
        #minimizeBtn {
            background-color: #b9d420;
        }
        
        #maximizeBtn {
            background-color: #2cd420;
        }
        
        #titlebox {
            color: black;
            font-size: 14px;
            margin: 0px;
            position: fixed;
        }
        
        windowcontrols {
            margin: 0px;
            padding: 0px;
        }
        
        
        #maincontainer {
            border-top-left-radius: 7px;
            border-bottom-left-radius: 10px;
            border-bottom-right-radius: 10px;
            background-color: gray;
            border: 2px solid white;
        }
        """

        style_provider = Gtk.CssProvider()
        style_provider.load_from_data(css)

        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(),   # ✅ correct
            style_provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

        box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        box.set_name("maincontainer")
        box.set_vexpand(True)
                
        window.set_child(box)
        window.present()
    
    def toggle_maximize(app, window):
        if window.is_maximized():
            window.unmaximize()
        else:
            window.maximize()

app = MyApp()
app.run()