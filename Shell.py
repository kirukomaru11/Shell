INFO = {
    "ID": "io.github.kirukomaru11.Shell",
    "Developer": "きるこ丸11号",
    "Comment": "Simple Wayland Portal/Shell",
    "Issue URL": "https://github.com/kirukomaru11/Shell/issues",
    "Website": "https://github.com/kirukomaru11/Shell",
    "Categories": ["System"],
    "Branding": ["#546f4c", "#85a57c"],
    "MimeTypes": ["inode/directory", "x-scheme-handler/http", "x-scheme-handler/https", "x-scheme-handler/about", "x-scheme-handler/unknown"]
}

PORTAL_PATH = "/org/freedesktop/portal/desktop"
PT_ID = "org.freedesktop.impl.portal"
PORTAL_DBUS = {
    f"{PT_ID}.Access": {
        "methods": {
            "AccessDialog": { "handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "parent_window": { "direction": "in", "type": "s" }, "title": { "direction": "in", "type": "s" }, "subtitle": { "direction": "in", "type": "s" }, "body": { "direction": "in", "type": "s" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, "results": { "direction": "out", "type": "a{sv}" } }
        }
    },
    f"{PT_ID}.Account": {
        "methods": {
            "GetUserInformation": { "handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "window": { "direction": "in", "type": "s" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, "results": { "direction": "out", "type": "a{sv}" } }
        }
    },
    f"{PT_ID}.AppChooser": {
        "methods": {
            "ChooseApplication": { "handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "parent_window": { "direction": "in", "type": "s" }, "choices": { "direction": "in", "type": "as" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, "results": { "direction": "out", "type": "a{sv}" } , },
            "UpdateChoices": { "handle": { "direction": "in", "type": "o" }, "choices": { "direction": "in", "type": "as" }, },
        }
     },
    f"{PT_ID}.Background": {
        "methods": {
            "GetAppState": { "apps": { "direction": "out", "type": "a{sv}" } , },
            "NotifyBackground": { "handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "name": { "direction": "in", "type": "s" }, "response": { "direction": "out", "type": "u" }, "results": { "direction": "out", "type": "a{sv}" } },
            "EnableAutostart": { "app_id": { "direction": "in", "type": "s" }, "enable": { "direction": "in", "type": "b" }, "commandline": { "direction": "in", "type": "as" }, "flags": { "direction": "in", "type": "u" }, "result": { "direction": "out", "type": "b" } },
        },
        "signals": { "RunningApplicationsChanged": { } },
     },
    f"{PT_ID}.DynamicLauncher": {
        "methods": {
            "PrepareInstall": { "handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "parent_window": { "direction": "in", "type": "s" }, "name": { "direction": "in", "type": "s" }, "icon_v": { "direction": "in", "type": "v" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, "results": { "direction": "out", "type": "a{sv}" }, },
            "RequestInstallToken": { "app_id": { "direction": "in", "type": "s" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, },
        },
        "properties": {
            "SupportedLauncherTypes": { "type": "u", "access": "read" },
            "version": { "type": "u", "access": "read" },
        }
     },
    f"{PT_ID}.Email": {
        "methods": {
            "ComposeEmail": { "handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "parent_window": { "direction": "in", "type": "s" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, "results": { "direction": "out", "type": "a{sv}" }, },
        }
     },
    f"{PT_ID}.FileChooser": {
        "methods": {
            "OpenFile": { "handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "parent_window": { "direction": "in", "type": "s" }, "title": { "direction": "in", "type": "s" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, "results": { "direction": "out", "type": "a{sv}" }, },
            "SaveFile": { "handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "parent_window": { "direction": "in", "type": "s" }, "title": { "direction": "in", "type": "s" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, "results": { "direction": "out", "type": "a{sv}" }, },
            "SaveFiles": { "handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "parent_window": { "direction": "in", "type": "s" }, "title": { "direction": "in", "type": "s" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, "results": { "direction": "out", "type": "a{sv}" }, }
        }
     },
    f"{PT_ID}.Inhibit": {
        "methods": {
            "Inhibit": { "handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "window": { "direction": "in", "type": "s" }, "flags": { "direction": "in", "type": "u" }, "options": { "direction": "in", "type": "a{sv}" } },
            "CreateMonitor": { "handle": { "direction": "in", "type": "o" }, "session_handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "window": { "direction": "in", "type": "s" }, "response": { "direction": "out", "type": "u" } },
            "QueryEndResponse": { "session_handle": { "direction": "in", "type": "o" } }
        },
        "signals": { "StateChanged": { "session_handle": "o", "state": "a{sv}" } }
    },
    f"{PT_ID}.Lockdown": {
        "properties": {
            "disable-printing": { "type": "b", "access": "readwrite" },
            "disable-save-to-disk": { "type": "b", "access": "readwrite" },
            "disable-application-handlers": { "type": "b", "access": "readwrite" },
            "disable-location": { "type": "b", "access": "readwrite" },
            "disable-camera": { "type": "b", "access": "readwrite" },
            "disable-microphone": { "type": "b", "access": "readwrite" },
            "disable-sound-output": { "type": "b", "access": "readwrite" },
        }
     },
    f"{PT_ID}.Notification": {
        "methods": {
            "AddNotification": { "app_id": { "direction": "in", "type": "s" }, "id": { "direction": "in", "type": "s" }, "notification": { "direction": "in", "type": "a{sv}" }, },
            "RemoveNotification": { "app_id": { "direction": "in", "type": "s" }, "id": { "direction": "in", "type": "s" }, },
        },
        "signals": { "ActionInvoked": { "app_id": "s", "id": "s", "action": "s", "parameter": "av" } },
        "properties": {
            "version": { "type": "u", "access": "read" },
            "SupportedOptions": { "type": "a{sv}", "access": "read" },
        }
    },
    f"{PT_ID}.Print": {
        "methods": {
            "PreparePrint": { "handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "parent_window": { "direction": "in", "type": "s" }, "title": { "direction": "in", "type": "s" }, "settings": { "direction": "in", "type": "a{sv}" }, "page_setup": { "direction": "in", "type": "a{sv}" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, "results": { "direction": "out", "type": "a{sv}" } },
            "Print": { "handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "parent_window": { "direction": "in", "type": "s" }, "title": { "direction": "in", "type": "s" }, "fd": { "direction": "in", "type": "h" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, "results": { "direction": "out", "type": "a{sv}" } },
        },
    },
    f"{PT_ID}.Request": {
        "methods": {
            "Close": {},
        },
    },
    f"{PT_ID}.Session": {
        "methods": {
            "Close": {},
        },
        "properties": {
            "version": { "type": "u", "access": "read" },
        }
    },
    f"{PT_ID}.ScreenCast": {
        "methods": {
            "CreateSession": { "handle": { "direction": "in", "type": "o" }, "session_handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, "results": { "direction": "out", "type": "a{sv}" } , },
            "SelectSources": { "handle": { "direction": "in", "type": "o" }, "session_handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, "results": { "direction": "out", "type": "a{sv}" } , },
            "Start": { "handle": { "direction": "in", "type": "o" }, "session_handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "parent_window": { "direction": "in", "type": "s" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, "results": { "direction": "out", "type": "a{sv}" } , },
        },
        "properties": {
            "version": { "type": "u", "access": "read" },
            "AvailableSourceTypes": { "type": "u", "access": "read" },
            "AvailableCursorModes": { "type": "u", "access": "read" },
        }
    },
    f"{PT_ID}.Screenshot": {
        "methods": {
            "Screenshot": { "handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "parent_window": { "direction": "in", "type": "s" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, "results": { "direction": "out", "type": "a{sv}" } , },
            "PickColor": { "handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "parent_window": { "direction": "in", "type": "s" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, "results": { "direction": "out", "type": "a{sv}" } , },
        },
        "properties": {
            "version": { "type": "u", "access": "read" },
            "AvailableTargets": { "type": "u", "access": "read" },
        }
     },
    f"{PT_ID}.Settings": {
        "methods": {
            "Read": { "namespace": { "direction": "in", "type": "s" }, "key": { "direction": "in", "type": "s" }, "value": { "direction": "out", "type": "v" } },
            "ReadAll": { "namespaces": { "direction": "in", "type": "as" }, "value": { "direction": "out", "type": "a{sa{sv}}" } },
        },
        "signals": { "SettingChanged": { "namespace": "s", "key": "s", "value": "v" } },
        "properties": {
            "version": { "type": "u", "access": "read" },
        }
     },
    f"{PT_ID}.Usb": {
        "methods": {
            "AcquireDevices": { "handle": { "direction": "in", "type": "o" }, "parent_window": { "direction": "in", "type": "s" }, "app_id": { "direction": "in", "type": "s" }, "devices": { "direction": "in", "type": "a(sa{sv}a{sv})" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, "results": { "direction": "out", "type": "a{sv}" } }
        },
        "properties": {
            "version": { "type": "u", "access": "read" },
        }
     },
    f"{PT_ID}.Wallpaper": {
        "methods": {
            "SetWallpaperURI": { "handle": { "direction": "in", "type": "o" }, "app_id": { "direction": "in", "type": "s" }, "parent_window": { "direction": "in", "type": "s" }, "uri": { "direction": "in", "type": "s" }, "options": { "direction": "in", "type": "a{sv}" }, "response": { "direction": "out", "type": "u" }, },
}}}

PERMISSION_STORE_DBUS = { f"{PT_ID}.PermissionStore": {
    "methods": {
        "Lookup": { "table": { "direction": "in", "type": "s" }, "id": { "direction": "in", "type": "s" }, "permissions": { "direction": "out", "type": "a{sas}"}, "data": { "direction": "out", "type": "v" } , },
        "Set": { "table": { "direction": "in", "type": "s" }, "create": { "direction": "in", "type": "b" }, "id": { "direction": "in", "type": "s" }, "app_permissions": { "direction": "in", "type": "a{sas}" }, "data": { "direction": "in", "type": "v" }, },
        "Delete": { "table": { "direction": "in", "type": "s" }, "id": { "direction": "in", "type": "s" }, },
        "SetValue": { "table": { "direction": "in", "type": "s" }, "create": { "direction": "in", "type": "b" }, "id": { "direction": "in", "type": "s" }, "data": { "direction": "in", "type": "v" }, },
        "SetPermission": { "table": { "direction": "in", "type": "s" }, "create": { "direction": "in", "type": "b" }, "id": { "direction": "in", "type": "s" }, "app": { "direction": "in", "type": "s" }, "permissions": { "direction": "in", "type": "as" }, },
        "DeletePermission": { "table": { "direction": "in", "type": "s" }, "id": { "direction": "in", "type": "s" }, "app": { "direction": "in", "type": "s" }},
        "GetPermission": { "table": { "direction": "in", "type": "s" }, "id": { "direction": "in", "type": "s" }, "app": { "direction": "in", "type": "s" }, "permissions": { "direction": "out", "type": "as" }},
        "List": { "table": { "direction": "in", "type": "s" }, "ids": { "direction": "out", "type": "as" }, }
    },
    "signals": { "Changed": { "table": "s", "id": "s", "deleted": "b", "data": "v", "permissions": "a{sas}" } },
    "properties": {
        "version": { "type": "u", "access": "read" }
    }
}}

PORTAL_DBUS.update(PERMISSION_STORE_DBUS)

import sys

from os import environ
environ["GDK_DEBUG"] = "no-portals"

from os import SEEK_SET, O_WRONLY, O_NONBLOCK, O_RDWR, O_CLOEXEC, O_RDONLY, WNOHANG
from os import open as os_open, fdopen, devnull, fork, setsid, dup2, set_blocking, pipe, read, write, lseek, close, execvp, waitpid

from struct import pack
from ctypes import *

CDLL(None).prctl(15, b"shell", 0, 0, 0)

try:
    layer_shell = CDLL("libgtk4-layer-shell.so")
except:
    layer_shell = False
    print("No Gtk4LayerShell")

try:
    gtk = CDLL("libgtk-4.so")
except:
    gtk = CDLL("libgtk-4.so.1")

try:
    from Utils import *
except ModuleNotFoundError:
    try:
        from .Utils import *
    except ModuleNotFoundError:
        print("No Utils")
        sys.exit()

try:
    adw = CDLL("libadwaita-1.so")
except:
    adw = CDLL("libadwaita-1.so.0")

adw.adw_settings_get_default.restype = c_void_p
adw_settings = adw.adw_settings_get_default()

adw.adw_settings_start_override.argtypes = [c_void_p]
for name in ("system_supports_color_schemes", "high_contrast", "color_scheme"):
    getattr(adw, f"adw_settings_override_{name}").argtypes = [c_void_p, c_int]
adw.adw_settings_override_color_scheme.argtypes = [c_void_p, c_int]

from io import FileIO
from re import compile as Regex
from ast import literal_eval
from json import loads as json, dumps as json_string, JSONDecoder, JSONDecodeError
from codecs import getincrementaldecoder
from string import ascii_lowercase, ascii_uppercase
from select import select
from fnmatch import fnmatch
from subprocess import Popen, PIPE, DEVNULL
from fcntl import ioctl
from sqlite3 import register_adapter
from types import MethodType
from colorsys import hls_to_rgb, rgb_to_hls
from math import pi

if layer_shell:
    try:
        from gi.repository import Gtk4LayerShell as layer_shell
    except:
        layer_shell = False

from gi.repository import GdkWayland

try:
    from gi.repository import Gst
except:
    Gst = False

if FLATPAK_ID:
    HOST_ENV = {}
    for i in Spawner("env").output.split("\n"):
        i = i.split("=", 1)
        if len(i) == 2:
            HOST_ENV[i[0]] = i[1]
    HOST_HOME = Path(ROOT, HOST_ENV.get("HOME", Path("home", GLib.getenv("USER"))))
    HOST_DATA = Path(ROOT, HOST_ENV.get("XDG_DATA_HOME", Path(HOST_HOME, ".local", "share")))
    HOST_SYSTEM_DATA = [Path(ROOT, i) for i in HOST_ENV.get("XDG_DATA_DIRS", "/usr/local/share/:/usr/share/").split(":") if i]
    paths = set()
    for i in HOST_ENV["PATH"].split(":"): paths.add(Path(ROOT, i))
    for i in environ["PATH"].split(":"): paths.add(i)
    environ["PATH"] = ":".join(paths)

from importlib import util, import_module

for app in ["Files", "Terminal"]:
    flatpak_app = ["flatpak", "app", INFO["ID"].replace(".Shell", f".{app}"), "current", "active", "files", "lib"]
    if FLATPAK_ID:
        f = Path(HOST_DATA, *flatpak_app)
        if exists(f):
            flatpak_app = f
        else:
            f = Path(ROOT, "var", "lib", *flatpak_app)
            if exists(f):
                flatpak_app = f
    else:
        f = Path(DATA, *flatpak_app)
        if exists(f):
            flatpak_app = f
        else:
            f = Path("var", "lib", *flatpak_app)
            if exists(f):
                flatpak_app = f
    if isinstance(flatpak_app, list):
        flatpak_app = ""
    if flatpak_app:
        folder = next((i for i in list_dir(flatpak_app) if i.startswith("python")), False)
        if folder:
            flatpak_app = Path(flatpak_app, folder, "site-packages", f"{app}.py")
        else:
            flatpak_app = ""
    if flatpak_app:
        try:
            spec = util.spec_from_file_location(app, flatpak_app)
            Module = util.module_from_spec(spec)
            spec.loader.exec_module(Module)
        except Exception as e:
            print(e)
            Module = False
    else:
        try:
            Module = import_module(app)
        except:
            Module = False
    if app == "Terminal":
        View = getattr(Module, "View", False)
    if app == "Files":
        Gtk.FileDialog = getattr(Module, "FileDialog", Gtk.FileDialog)
    Module = None

try:
    wayland = CDLL("libwayland-client.so")
except:
    wayland = CDLL("libwayland-client.so.0")

try:
    gbm = CDLL("libgbm.so.1")
    gbm.gbm_create_device.argtypes = [c_int]
    gbm.gbm_create_device.restype = c_void_p
    gbm.gbm_bo_create.argtypes = [c_void_p, c_uint32, c_uint32, c_uint32, c_uint32]
    gbm.gbm_bo_create.restype = c_void_p
    gbm.gbm_bo_get_fd.argtypes = [c_void_p]
    gbm.gbm_bo_get_fd.restype = c_int
    gbm.gbm_bo_get_stride.argtypes = [c_void_p]
    gbm.gbm_bo_get_stride.restype = c_uint32
    gbm.gbm_bo_get_modifier.argtypes = [c_void_p]
    gbm.gbm_bo_get_modifier.restype = c_uint64
    from gi.repository import GstAllocators, GstVideo
except:
    gbm = False

pythonapi.PyCapsule_GetPointer.restype = c_void_p
pythonapi.PyCapsule_GetPointer.argtypes = [py_object]

def gtk_get_pointer(s, f):
    getattr(gtk, f).restype, getattr(gtk, f).argtypes  = c_void_p, [c_void_p]
    return getattr(gtk, f)(pythonapi.PyCapsule_GetPointer(s.__gpointer__, None))

class WlInterface(Structure):
    _instances = {}
    _types = {}
    def __init__(self, name="", version=1, requests=None, events=None):
        if requests:
            arr_type = WlMessage * len(requests)
            requests = arr_type(*tuple(WlMessage(i[0].encode(), i[1].encode(), i[2] if len(i) == 3 else WlInterface.types(None)) for i in requests))
        if events:
            arr_type = WlMessage * len(events)
            events = arr_type(*tuple(WlMessage(i[0].encode(), i[1].encode(), i[2] if len(i) == 3 else WlInterface.types(None)) for i in events))
        self._requests_ref = requests
        self._events_ref = events
        super().__init__(name=name.encode(), version=version, method_count=len(requests) if requests else 0, methods=requests, event_count=len(events) if events else 0, events=events)
        self.__class__._instances[name] = self

    @classmethod
    def __class_getitem__(cls, item): return cls._instances.get(item, None)

    @classmethod
    def set(cls, item, value):
        cls._instances[item] = value

    @staticmethod
    def type(*interfaces):
        arr_type = POINTER(WlInterface) * len(interfaces)
        return arr_type(*tuple(pointer(i) if i else i for i in interfaces))

    @staticmethod
    def types(*names):
        n = ",".join(str(i) for i in names)
        if n in WlInterface._types: return WlInterface._types[n]
        WlInterface._types[n] = WlInterface.type(*[WlInterface[i] if isinstance(i, str) else i for i in names])
        return WlInterface._types[n]

class WlProxy(GObject.Object):
    _dict = {}
    _dispatchs = {}
    dispatcher_function = GObject.Property(type=object)
    interface = GObject.Property(type=object)
    pointer = GObject.Property(type=object)
    def __init__(self, interface, pointer):
        super().__init__()
        self.interface = interface
        self.pointer = pointer
        for n, i in enumerate(interface.methods):
            if n + 1 > interface.method_count: break

            name = i.name.decode()
            setattr(self, name, MethodType(self.__class__.make_method(i, n), self))
        self.__class__._dict[self.pointer] = self

    @classmethod
    def from_params(cls, obj): return obj.pointer

    @staticmethod
    def make_method(method, opcode):
        def do_method(self, *args):
            if not (self.pointer and self.interface): return
            if opcode == 0 and self.interface.name.decode() == "wl_registry":
                interface, name, version = args
                arguments, interface = WlArgument.from_args([("u", name), ("s", interface.name), ("u", version), interface])
                return WlProxy(interface, wayland.wl_proxy_marshal_array_constructor_versioned(self.pointer, opcode, arguments, byref(interface), version))
            else:
                signature = method.signature.decode()
                _args = []
                current = -1
                new_id_n = -1
                nullable = False
                for i in signature:
                    if i == "?":
                        nullable = True
                    elif i == "n":
                        new_id_n += 1
                        n = new_id_n
                        if current >= 0:
                            n += current or 1
                        _args.append(method.types[n][0])
                        if nullable:
                            nullable = False
                    else:
                        current += 1
                        if nullable:
                            nullable = False
                            if current >= len(args): continue
                        v = args[current]
                        if isinstance(v, WlProxy):
                            v = v.pointer
                        _args.append((i, v))
                arguments, interface = WlArgument.from_args(_args)
                if interface:
                    r = WlProxy(interface, wayland.wl_proxy_marshal_array_constructor_versioned(self.pointer, opcode, arguments, byref(interface), interface.version))
                else:
                    r = wayland.wl_proxy_marshal_array(self.pointer, opcode, arguments)
                if method.name.decode() == "destroy": self.do_dispose()
                return r
        return do_method

    def do_dispose(self):
        self.dispatcher_function = None
        if self.pointer in self.__class__._dispatchs:
            del self.__class__._dispatchs[self.pointer]
        if self.pointer in self.__class__._dict:
            del self.__class__._dict[self.pointer]
        self.pointer = None
        self.interface = None

    def dispatcher(self, function):
        if not self.pointer: return
        p = self.dispatcher_function
        self.dispatcher_function = function
        if not p:
            wayland.wl_proxy_add_dispatcher(self.pointer, self.__class__.do_dispatch, None, None)
            self.__class__._dispatchs[self.pointer] = self

    def do_dispatch(data, proxy, opcode, message, args):
        self = WlProxy._dispatchs.get(proxy, False)
        if self:
            a = []
            s = self.interface.events[opcode].signature.decode().replace("?", "")
            event = self.interface.events[opcode].name.decode()
            for n in range(10):
                s = s.replace(str(n), "")
            for n, i in enumerate(s):
                if i == "n":
                    i = "o"
                f = getattr(args[n], i, False)
                if i == "o" and f:
                    f = self.__class__.get(self.interface.events[opcode].types[n][0], f)
                if i == "s" and isinstance(f, bytes):
                    f = f.decode()
                if f != False: a.append(f)
            self.dispatcher_function(self, event, a)
        return 0

    @staticmethod
    def get(interface, p):
        if p in WlProxy._dict:
            p = WlProxy._dict[p]
        else:
            p = WlProxy(interface, p)
        return p

class WlMessage(Structure):
    _fields_ = [("name", c_char_p), ("signature", c_char_p), ("types", POINTER(POINTER(WlInterface)))]

class WlArgument(Union):
    _fields_ = [("i", c_int32), ("u", c_uint32), ("f", c_int32), ("s", c_char_p), ("o", c_void_p), ("n", c_uint32), ("a", c_void_p), ("h", c_int32)]

    @staticmethod
    def from_args(args=None):
        args = args or []
        arguments = (WlArgument * len(args))()
        interface = None
        for n, i in enumerate(args):
            if isinstance(i, WlInterface):
                interface = i
                arguments[n].o = None
            else:
                setattr(arguments[n], i[0], c_int32(int(round(i[1] * 256))) if i[0] == "f" and isinstance(i[1], float) else i[1].encode() if i[0] == "s" and isinstance(i[1], str) else i[1])
        return (arguments, interface)

WlInterface._fields_ = [("name", c_char_p), ("version", c_int), ("method_count", c_int), ("methods", POINTER(WlMessage)), ("event_count", c_int), ("events", POINTER(WlMessage)),]

WlDispatcher = CFUNCTYPE(c_int, c_void_p, c_void_p, c_uint32, POINTER(WlMessage), POINTER(WlArgument))
wayland.wl_proxy_add_dispatcher.argtypes = [c_void_p, WlDispatcher, c_void_p, c_void_p]
wayland.wl_proxy_add_dispatcher.restype = c_int
WlProxy.do_dispatch = WlDispatcher(WlProxy.do_dispatch)

wayland.wl_proxy_marshal_array_constructor_versioned.argtypes = [c_void_p, c_uint32, POINTER(WlArgument), POINTER(WlInterface), c_uint32]
wayland.wl_proxy_marshal_array_constructor_versioned.restype = c_void_p
wayland.wl_proxy_marshal_array.argtypes = [c_void_p, c_uint32, POINTER(WlArgument)]
wayland.wl_proxy_marshal_array.restype = c_void_p

for i in ("display", "seat", "keyboard", "pointer", "surface", "output", "registry", "buffer", "shm", "shm_pool"): WlInterface.set(i, WlInterface.in_dll(wayland, f"wl_{i}_interface"))

class Wayland:
    def __init__(self):
        if Settings.wayland_client:
            self.__class__.registry = WlProxy(WlInterface["display"], gtk_get_pointer(Gdk.Display.get_default(), "gdk_wayland_display_get_wl_display")).get_registry()
            self.__class__.registry.dispatcher(self.__class__.registry_dispatcher)
            self.__class__.interfaces = {}
            Gdk.Display.get_default().sync()
        else:
            self.__class__.interfaces = {}

    @classmethod
    def registry_dispatcher(cls, proxy, event, args):
        if event == "global":
            name, interface, version = args
            cls.interfaces[interface] = (name, version)

    @classmethod
    def bind(cls, interface, force=False):
        if cls.interfaces.get(interface.name.decode(), (-1, -1))[1] >= interface.version or (interface.version >= cls.interfaces.get(interface.name.decode(), (-1, -1))[1] and force): return cls.registry.bind(interface, *cls.interfaces[interface.name.decode()])

class LayerShell(Window):
    def __init__(self, layer="BACKGROUND", keyboard_mode="NONE", exclusive_zone=-1, anchor=(True, True, True, True), target=False, margin=(0, 0, 0, 0), css_name=None):
        if not css_name:
            css_name = self.__class__.__name__.lower()
        super().__init__(css_name=css_name)
        self.set_properties(default_width=1, default_height=1, height_request=1, width_request=1, title=self.__class__.__name__, decorated=False, focusable=target, can_focus=target, can_target=target, css_classes=("shell-window",))
        l = layer_shell
        if l:
            l.init_for_window(self)
            l.set_namespace(self, self.get_css_name())
            l.set_layer(self, getattr(l.Layer, layer))
            l.set_keyboard_mode(self, getattr(l.KeyboardMode, keyboard_mode))
            l.set_exclusive_zone(self, exclusive_zone)
        else: self.set_properties(maximized=True)
        if not target:
            self.present()
            if l: self.get_surface().set_input_region(None)
        if l:
            for n, i in enumerate((l.Edge.TOP, l.Edge.RIGHT, l.Edge.LEFT, l.Edge.BOTTOM)):
                l.set_anchor(self, i, anchor[n])
                l.set_margin(self, i, margin[n])

    @staticmethod
    def get_all(): return [i for i in Gtk.Window.list_toplevels() if isinstance(i, LayerShell)]

class Selector(LayerShell):
    cancellable = GObject.Property(type=Gio.Cancellable)
    overlay = GObject.Property(type=Gtk.Overlay)
    function_data = GObject.Property(type=object)
    function = GObject.Property(type=object)
    draw = GObject.Property(type=Gtk.DrawingArea)
    square_width = GObject.Property(type=int)
    square_height = GObject.Property(type=int)
    x = GObject.Property(type=int)
    y = GObject.Property(type=int)
    copy = GObject.Property(type=bool, default=False)
    single_pixel = GObject.Property(type=bool, default=False)
    def __init__(self, function=None, function_data=None, single_pixel=False, copy=False, cancellable=None):
        super().__init__(layer="OVERLAY", keyboard_mode="EXCLUSIVE")
        self.cancellable = cancellable
        if self.cancellable: self.cancellable.connect(self.finish)
        self.copy = copy
        self.single_pixel = single_pixel
        self.function_data = function_data
        self.function = function
        self.set_cursor(Gdk.Cursor.new_from_name("crosshair", None))
        self.mouse = self.drag_to = self.drag_start = (0, 0)
        self.draw = Gtk.DrawingArea(can_target=False, can_focus=False, focus_on_click=False)
        self.draw.connect("resize", Window.reset_draw)
        self.draw.set_draw_func(self.__class__.draw_func)
        self.overlay = Gtk.Overlay()
        self.overlay.add_overlay(self.draw)
        self.set_content(self.overlay)
        self.present()

    @staticmethod
    def on_event_motion(e, x, y):
        e.get_widget().get_root().mouse = (x, y)
        if e.get_widget().get_root().single_pixel: e.get_widget().get_root().draw.queue_draw()

    @staticmethod
    def rounded_rect(cr, x, y, w, h, r):
        cr.new_sub_path()
        cr.arc(x+w-r, y+r, r, -pi/2, 0)
        cr.arc(x+w-r, y+h-r, r, 0, pi/2)
        cr.arc(x+r, y+h-r, r, pi/2, pi)
        cr.arc(x+r, y+r, r, pi, 3*pi/2)
        cr.close_path()

    @staticmethod
    def draw_func(d, cr, w, h):
        self = d.get_root()
        if self.single_pixel:
            if not hasattr(self.overlay.get_child(), "get_paintable"): return
            if not hasattr(self, "texture"):
                node = Paintable.crop(self.overlay.get_child().get_paintable(), node=True)
                self.texture = Paintable.render_texture(node)
                self.pixels = Paintable.to_pixels(self.texture)
            z = 5
            x, y = self.mouse
            size, radius, swatch_h = 50, 10, 30
            bx, by = x - size / 2, y - size / 2
            tw, th = self.texture.get_width(), self.texture.get_height()
            px, py = max(0, min(int(x), tw - 1)), max(0, min(int(y), th - 1))
            r, g, b, a = self.pixels[py * tw + px]
            total_h = size + swatch_h
            cr.save()
            self.__class__.rounded_rect(cr, bx, by, size, total_h, radius)
            cr.clip()
            rect = Graphene.Rect()
            rect.init(bx + size / 2 - x * z, by + size / 2 - y * z, tw * z, th * z)
            Gsk.TextureScaleNode.new(self.texture, rect, Gsk.ScalingFilter.NEAREST).draw(cr)
            cr.rectangle(bx, by + size, size, swatch_h)
            cr.set_source_rgba(r / 255, g / 255, b / 255, a / 255)
            cr.fill()
            cr.restore()
            return
        if self.drag_start == (0, 0): return
        ds = self.compute_point(self.get_content(), Graphene.Point.init(Graphene.Point(), *self.drag_start))[-1]
        dt = self.compute_point(self.get_content(), Graphene.Point.init(Graphene.Point(), *self.drag_to))[-1]
        self.x, self.y = min(ds.x, dt.x), min(ds.y, dt.y)
        self.square_width, self.square_height = abs(dt.x - ds.x), abs(dt.y - ds.y)
        cr.set_source_rgba(0, 0, 0, 0.4)
        cr.rectangle(0, 0, w, h)
        cr.fill()
        cr.set_operator(0)
        cr.rectangle(self.x, self.y, self.square_width, self.square_height)
        cr.fill()
        cr.set_operator(2)

    @staticmethod
    def on_gesture_drag_drag_begin(e, x, y):
        self = e.get_widget()
        if self.single_pixel: return e.reset()
        self.drag_start = (x, y)
        self.drag_to = (x, y)

    @staticmethod
    def on_gesture_drag_drag_update(e, x, y):
        self = e.get_widget()
        if self.single_pixel: return e.reset()
        Window.draw_drag_update(e, x, y)

    @staticmethod
    def on_click(e, *args):
        self = e.get_widget().get_root()
        b = e.get_current_button()
        if isinstance(e, Gtk.GestureClick):
            n, x, y, signal = args
        else:
            x, y, signal = args
        e.set_state(Gtk.EventSequenceState.NONE)
        Task.invoke(e.reset)
        if b != 1: return self.finish(abort=True)
        if signal != "pressed": return
        if not self.single_pixel: return
        self.x, self.y = x, y
        self.square_width = self.square_height = 1
        self.finish(abort=False)

    def finish(self, abort=True, copy=False):
        self.cancellable = None
        if abort or not self.get_surface():
            args = False
        else:
            args = [self.get_display().get_monitor_at_surface(self.get_surface()), self.x or -1, self.y or -1, self.square_width, self.square_height]
            if self.copy: args.append(copy)
            args = tuple(args)
        self.close()
        if self.function and self.function_data != None: Task.invoke(self.function, args, self.function_data)
        elif self.function: Task.invoke(self.function, args)
        self.function = self.function_data = None

    @staticmethod
    def on_gesture_drag_drag_end(e, x, y):
        self = e.get_widget()
        if self.single_pixel or not self.get_mapped(): return
        Window.reset_draw(self)
        if self.square_width == 0 and self.square_height == 0: return
        self.finish(abort=False)

    @staticmethod
    def on_key_pressed(e, v, c, s):
        if v == Gdk.KEY_Escape: e.get_widget().get_root().finish()
        if Gdk.ModifierType.CONTROL_MASK in s and v in (Gdk.KEY_c, Gdk.KEY_C) and e.get_widget().get_root().copy: e.get_widget().get_root().finish(abort=False, copy=True)

    @staticmethod
    def get_all(): return [i for i in LayerShell.get_all() if isinstance(i, Selector)]

class Background(LayerShell):
    clock = GObject.Property(type=Gtk.MenuButton)
    context = GObject.Property(type=Gtk.PopoverMenu)
    overlay = GObject.Property(type=Gtk.Overlay)
    current = False

    def __init__(self):
        global Background
        Background = self
        super().__init__(target=True)
        self.sync()

    def sync(self):
        if not Settings.background:
            if self.get_mapped(): self.set_visible(False)
            self.set_content(None)
            self.overlay = None
            if self.current: GLib.source_remove(self.current)
            self.current = False
            return
        if not self.overlay:
            snapshot = Gtk.Snapshot()
            rec = Graphene.Rect()
            Graphene.Rect.init(rec, 0, 0, 1, 1)
            snapshot.append_color(RGBA("#00000000"), rec)
            self.overlay = Gtk.Overlay(child=Gtk.Picture(paintable=snapshot.to_paintable(), opacity=0.1))
            self.set_content(self.overlay)
            menu = Menu({
                "Show Clock": "win.clock",
                "Clock Format": "win.change-clock-format",
                })
        if not self.context:
            self.context = Gtk.PopoverMenu(menu_model=menu, has_arrow=False)
        if not self.lookup_action("change-clock-format"):
            self.add_action(Gio.SimpleAction.new("change-clock-format"))
            self.lookup_action("change-clock-format").connect("activate", self.__class__.change_clock_format)
            App.default.data.persist_action(self, "Clock Format", ("Background Clock Format", "%H:%M"), "Settings", "Value", "Key = ?", ("Background Clock Format",))
            App.default.data.persist_action(self, "Clock Update", ("Background Clock Update", "Minute"), "Settings", "Value", "Key = ?", ("Background Clock Update",)).connect("notify::state", self.update_clock)
            App.default.data.persist_action(self, "Clock", ("Background Show Clock", False), "Settings", "Value", "Key = ?", ("Background Show Clock",)).connect("notify::state", self.toggle_clock)
        self.toggle_clock()
        self.present()

    @staticmethod
    def on_event_enter(e, x, y): Task.invoke(Wallpaper.remove_css_class, "overview")

    def do_change_clock_format(d): Background.lookup_action("clock-format").set_state(get_variant(d.get_extra_child().get_text()))

    def change_clock_format(*_):
        d = EntryPrompt(heading="Clock Format", callback=Background.do_change_clock_format)
        d.present()
        d.get_extra_child().set_text(Background.lookup_action("clock-format").get_state().unpack())

    def on_click(e, *args):
        self = e.get_widget().get_root()
        b = e.get_current_button()
        if isinstance(e, Gtk.GestureClick):
            n, x, y, signal = args
        else:
            x, y, signal = args
        if signal != "pressed": return
        w = self.overlay.pick(x, y, Gtk.PickFlags.DEFAULT)
        w = w.get_ancestor(Gtk.MenuButton) if w else None
        if w: return w.set_active(not w.get_active())
        if isinstance(e, Gtk.GestureClick) and b != 3: return
        self.show_popover_at_widget(self.context, self, x, y)

    @staticmethod
    def update_clock(*_):
        if Background.current: GLib.source_remove(Background.current)
        Background.current = False
        mono_us = GLib.get_monotonic_time()
        us_until_next = 1e6 - (mono_us % 1e6)
        ms_until_next = max(1, us_until_next // 1e3)
        GLib.timeout_add(ms_until_next, Background.align)

    @staticmethod
    def toggle_clock(*_):
        s = Background.lookup_action("clock").get_state().unpack()
        if s and not Background.clock:
            Background.clock = Gtk.MenuButton(css_classes=("clock",), hexpand=True, vexpand=True, halign=Gtk.Align.CENTER, valign=Gtk.Align.START, popover=Gtk.Popover(child=Gtk.Calendar()), child=Gtk.Label())
            Background.get_content().add_overlay(Background.clock)
        if Background.clock: Background.clock.set_visible(s)
        if not s: return
        Background.update_clock()

    def update(self):
        self.current = False
        self.clock.get_child().set_label(GLib.DateTime.new_now_local().format(self.lookup_action("clock-format").get_state().unpack()))
        return self.clock.get_visible()

    def align(self):
        self.update()
        if self.current: GLib.source_remove(self.current)
        self.current = GLib.timeout_add(1e3 * 1, self.update)

class Wallpaper(LayerShell):
    overlay = GObject.Property(type=Gtk.Overlay)
    before = GObject.Property(type=Adw.Bin)
    wm_connect = False
    def __init__(self):
        global Wallpaper
        Wallpaper = self
        super().__init__()
        self.sync()

    def sync(self):
        if self.wm_connect: WM.disconnect(self.wm_connect)
        if not Settings.wallpaper:
            if self.get_mapped(): self.set_visible(False)
            self.set_content(None)
            self.overlay = None
            self.wm_connect = False
            return
        self.wm_connect = WM.connect("notify::is-overview", self.__class__.overview_changed)
        if not self.before:
            self.before = Adw.Bin(css_name="before", hexpand=True, vexpand=True)
        if not self.overlay:
            self.overlay = Gtk.Overlay(child=Adw.Bin())
            self.overlay.add_overlay(self.before)
            self.set_content(self.overlay)
        self.present()

    @staticmethod
    def overview_changed(*_): Task.invoke(Wallpaper.add_css_class if WM.is_overview else Wallpaper.remove_css_class, "overview")

class GamepadEmulator:
    cross = 304
    circle = 305
    square = 307
    triangle = 308
    lx = 0
    ly = 1
    lt = 2
    rx = 3
    ry = 4
    rt = 5
    l1 = 310
    r1 = 311
    share = 314
    options = 315
    l3 = 317
    r3 = 318
    ps = 316
    leftright, updown = 16, 17

    def __init__(self):
        super().__init__()
        self.fd = os_open("/dev/uinput", O_WRONLY | O_NONBLOCK)
        e = 0x40045564
        for i in [self.circle, self.cross, self.triangle, self.square, self.l1, self.r1, self.share, self.options, self.l3, self.r3, self.ps]:
            ioctl(self.fd, e, 1)
            ioctl(self.fd, 0x40045565, i)
        for i in [self.lx, self.ly, self.lt, self.rx, self.ry, self.rt, self.leftright, self.updown]:
            ioctl(self.fd, e, 3)
            ioctl(self.fd, 0x40045567, i)
        absmin = [0] * 64
        absmax = [0] * 64
        absmin[self.lx] = 0
        absmax[self.lx] = 255
        absmin[self.ly] = 0
        absmax[self.ly] = 255
        absmin[self.rx] = 0
        absmax[self.rx] = 255
        absmin[self.ry] = 0
        absmax[self.ry] = 255
        absmin[self.lt] = 0
        absmax[self.lt] = 255
        absmin[self.rt] = 0
        absmax[self.rt] = 255
        absmin[self.leftright] = -1
        absmax[self.leftright] = 1
        absmin[self.updown] = -1
        absmax[self.updown] = 1
        uidev = pack("80sHHHHI", b"Microsoft X-Box 360 pad", 0x03, 1118, 654, 272, 0)
        uidev += pack("64i", *absmax)
        uidev += pack("64i", *absmin)
        uidev += pack("64i", *([0] * 64))
        uidev += pack("64i", *([0] * 64))
        write(self.fd, uidev)
        ioctl(self.fd, 0x5501)

    def handle(self, name, v):
        if name in ("circle", "cross", "triangle", "square", "share", "options", "l1", "r1", "l3", "r3"): self.button(getattr(self.__class__, name), v)
        if name in ("rx", "ry", "rt", "ly", "lx", "lt"): self.axis(getattr(self.__class__, name), v)
        if name == "left": self.axis(self.leftright, -1 if v else 0)
        if name == "right": self.axis(self.leftright, 1 if v else 0)
        if name == "up": self.axis(self.updown, -1 if v else 0)
        if name == "down": self.axis(self.updown, 1 if v else 0)

    def dispose(self):
        try:
            ioctl(self.fd, 0x5502)
            close(self.fd)
        except: pass
        if hasattr(self, "fd"): del self.fd

    def emit(self, etype, code, value):
        if not hasattr(self, "fd"): return
        try: write(self.fd, pack("llHHi", 0, 0, etype, code, value))
        except: self.dispose()

    def sync(self): self.emit(0x00, 0, 0)

    def axis(self, code, value):
        self.emit(0x03, code, value)
        self.sync()

    def button(self, code, pressed):
        self.emit(0x01, code, int(pressed))
        self.sync()

class Controller(GObject.Object):
    type = GObject.Property(type=str)
    sink_name = GObject.Property(type=str)
    device = GObject.Property(type=str)
    addr = GObject.Property(type=str)
    audio_id = GObject.Property(type=str)
    report_size = GObject.Property(type=int)
    valid_report_id = GObject.Property(type=int)
    battery = GObject.Property(type=int)
    charging = GObject.Property(type=bool, default=False)

    audio_output = GObject.Property(type=str, default="None")

    _1_zero = bytearray(1)
    _4_zeros = bytearray(4)

    @GObject.Property(type=bool, default=False)
    def grabbed(self): return getattr(self, "_grabbed", False)

    @grabbed.setter
    def grabbed(self, value):
        self._grabbed = value
        self.rgb = self.rgb
        if not hasattr(self, "event_devices"): return
        for i in self.event_devices:
            try: ioctl(i, 0x40044590, int(self.grabbed))
            except: pass
    locked = GObject.Property(type=bool, default=False)

    mouse_sensitivity = GObject.Property(type=float, default=8.0, minimum=1.0, maximum=100.0)
    scroll_sensitivity = GObject.Property(type=float, default=6.0, minimum=1.0, maximum=100.0)

    weak_rumble = GObject.Property(type=int, minimum=0, maximum=100)
    strong_rumble = GObject.Property(type=int, minimum=0, maximum=100)
    flash_bright = GObject.Property(type=int)
    flash_dark = GObject.Property(type=int)
    volume_headphones = GObject.Property(type=int, default=50, minimum=0, maximum=100)
    volume_microphone = GObject.Property(type=int, default=50, maximum=100)
    volume_speakers = GObject.Property(type=int, default=50, minimum=0, maximum=100)

    audio_pipeline = GObject.Property(type=GObject.Object)

    headphones = GObject.Property(type=bool, default=False)
    microphone = GObject.Property(type=bool, default=False)
    ext = GObject.Property(type=bool, default=False)

    rgb = GObject.Property(type=Gdk.RGBA)

    @GObject.Property(type=bool, default=False)
    def emulate_xbox_gamepad(self): return getattr(self, "_emulate_xbox_gamepad", False)

    @emulate_xbox_gamepad.setter
    def emulate_xbox_gamepad(self, value):
        self._emulate_xbox_gamepad = value
        if not self.emulate_xbox_gamepad and hasattr(self, "emulator"):
            self.emulator.dispose()
            del self.emulator
        if self.emulate_xbox_gamepad and not hasattr(self, "emulator"):
            self.grabbed = True
            self.emulator = GamepadEmulator()
        elif not self.desktop:
            self.grabbed = True

    @GObject.Property(type=bool, default=False)
    def desktop(self): return getattr(self, "_desktop", False)

    @desktop.setter
    def desktop(self, value):
        self._desktop = value
        if self.desktop:
            self.grabbed = True
        elif not self.emulate_xbox_gamepad:
            self.grabbed = False

    def __init__(self, device, addr, t):
        super().__init__()
        self.addr = addr
        self.sent_battery_notification = False
        self.comboed = set()
        self.device = device
        self.type = t
        if self.type == "bluetooth":
            self.report_size = 78
            self.valid_report_id = 0x11
        else:
            self.report_size = 64
            self.valid_report_id = 0x01
        self.report_fd = os_open(device, O_RDWR)
        self.fd = FileIO(self.report_fd, "wb+", closefd=False)
        self.buf = bytearray(self.report_size)
        self.event_devices = []
        n = basename(device)
        r = f"/sys/class/hidraw/{n}/device/input/"
        for inp in list_dir(r):
            for i in list_dir(Path(r, inp)):
                if i.startswith("event"): self.event_devices.append(os_open(f"/dev/input/{i}", O_RDONLY))
        if Gst and self.type == "bluetooth":
            self.sink_name = f'shell-ds4-{self.addr.replace(":", "-")}'
            self.connect("notify::audio-output", self.__class__.audio_changed)
        Task(self.read).start()
        for i in ("rgb", "volume-headphones", "volume-microphone", "volume-peakers", "weak-rumble", "strong-rumble"): self.connect(f"notify::{i}", self.__class__.setting_changed)
        self.rgb = RGBA("#000000")
        self.__class__.list.append(self)

    @staticmethod
    def setting_changed(self, p):
        if (not self.audio_pipeline or self.audio_output == "None") and hasattr(self, "fd"):
            try: self.fd.write(self._11_report() if self.type == "bluetooth" else self._05_report())
            except: Task.invoke(self.remove)

    @staticmethod
    def audio_changed(self, p):
        if not Gst: return
        if self.audio_output == "None":
            if self.audio_id: Spawner(f"pactl unload-module {self.audio_id}", detach=True)
            self.audio_id = ""
            MediaStream.destroy_pipeline(self.audio_pipeline)
            self.audio_pipeline = None
        elif not self.audio_pipeline:
            if not Gst.is_initialized(): Gst.init()
            if not Gst.ElementFactory.find("sbcenc"):
                print("Controller: sbcenc not found")
                return
            rate = "48000"
            channels = "2"
            self.audio_id = Spawner(f'pactl load-module module-null-sink sink_name="{self.sink_name}" rate="{rate}" channels="{channels}" sink_properties="device.description=\'DualShock\\ 4\'"').output.split("\n")[0]
            self.audio_pipeline = Gst.parse_bin_from_description(f'pulsesrc device="{self.sink_name}.monitor" ! sbcenc ! audio/x-sbc,channels={channels},rate={rate},channel-mode={"stereo" if channels == "2" else "mono"},blocks=16,subbands=8,bitpool=30 ! queue ! appsink async=false sync=false emit-signals=true name=Sink')
            self.audio_pipeline.get_by_name("Sink").connect("new-sample", self.__class__.new_sample, self)
            self.audio_pipeline.set_state(Gst.State.PLAYING)

    def get_controls(self):
        wr = format(int(self.weak_rumble % 255), "02x")
        sr = format(int(self.strong_rumble % 255), "02x")
        r = format(int(self.rgb.red * 255), "02x")
        g = format(int(self.rgb.green * 255), "02x")
        b = format(int(self.rgb.blue * 255), "02x")
        fb = format(self.flash_bright, "02x")
        fd = format(self.flash_dark, "02x")
        vl = format(0 if not self.audio_output == "Headset" else int((self.volume_speakers / 0x4F) * 100), "02x")
        vr = format(0 if not self.audio_output == "Headset" else int((self.volume_speakers / 0x4F) * 100), "02x")
        vm = format(int((max(0x01, self.volume_microphone) / 0x40) * 100), "02x")
        vs = format(0 if not self.audio_output == "Speakers" else int((self.volume_speakers / 0x4F) * 100), "02x")
        d = (b"\xF3" if self.type == "bluetooth" else b"\xF7") + (self.__class__._1_zero * 2)
        unk1 = format(5, "02x")
        unk2 = format(1, "02x")
        d += bytes.fromhex(f"{wr} {sr} {r} {g} {b} {fb} {fd}")
        d += self.__class__._1_zero * 8
        d += bytes.fromhex(f"{vl} {vr} {vm} {vs} {unk1} {unk2}")
        d += self.__class__._1_zero * (70 - len(d))
        return d

    def frame_number(self, inc):
        n = getattr(self, "frame_n", 0)
        res = pack("<H", n)
        self.frame_n = n + inc
        if self.frame_n > 0xFFFF:
          self.frame_n = 0
        return res

    def _05_report(self):
        data = b"\x05" + self.get_controls()
        data += self.__class__._1_zero * (32 - len(data))
        return data

    def _11_report(self):
        data = b"\x11\x00\xFF" + self.get_controls()
        data += self.__class__._1_zero * (78 - len(data))
        return data

    def _19_report(self, ad):
        audio_header = bytes(0x24 if self.audio_output == "Headset" else 0x02 if self.audio_output == "Speakers" else 0x03)
        if self.audio_output == "None":
            ad = self.__class__._1_zero
        data = b"\x19\x00\xFF" + self.get_controls() + self.__class__._4_zeros + self.frame_number(4) + audio_header + ad
        data += self.__class__._1_zero * (547 - len(data))
        return data

    @staticmethod
    def new_sample(sink, self):
        sample = sink.emit("pull-sample")
        if sample is None: return Gst.FlowReturn.ERROR
        buffer = sample.get_buffer()
        success, map_info = buffer.map(Gst.MapFlags.READ)
        if success:
            data = bytes(map_info.data)
            try: self.fd.write(self._19_report(data))
            except: pass
            buffer.unmap(map_info)
        return Gst.FlowReturn.OK

    def read(self):
        while True:
            try:
                ret = self.fd.readinto(self.buf)
            except: break
            if ret < self.report_size or self.buf[0] != self.valid_report_id: print(self.addr, "weird report", [hex(i) for i in self.buf])
            else: self.handle_report(memoryview(self.buf))

    def handle_report(self, buf):
        n = 0 if self.type == "bluetooth" else -2
        info = buf[n+32]
        charging = (info & 0x10) != 0
        battery = info & 0x0F
        if self.charging != charging or self.battery != battery:
            self.charging = charging
            self.battery = battery
            if self.type == "bluetooth" and not self.charging and 2 > self.battery:
                if not self.sent_battery_notification:
                    self.sent_battery_notification = True
                    Notification(app=INFO["ID"], title="DualShock 4", description=f"{self.addr}\n10% battery remaining")
            else: self.sent_battery_notification = False
        c = buf[n+9]
        self.handle_value("ps", (c & 1) != 0)
        if not self.grabbed or self.locked: return
        self.handle_value("touchpad", (c & 2) != 0)
        self.handle_value("lx", buf[n+3], False, True)
        self.handle_value("ly", buf[n+4], False, True)
        self.handle_value("rx", buf[n+5], False, True)
        self.handle_value("ry", buf[n+6], False, True)
        self.handle_value("lt", buf[n+10], False, True)
        self.handle_value("rt", buf[n+11], False, True)
        b = buf[n+7]
        self.handle_value("cross", (b & 32) != 0)
        self.handle_value("circle", (b & 64) != 0)
        self.handle_value("triangle", (b & 128) != 0)
        self.handle_value("square", (b & 16) != 0)
        m = buf[n+8]
        self.handle_value("options", (m & 32) != 0)
        self.handle_value("share", (m & 16) != 0)
        d = buf[n+7] % 16
        self.handle_value("up", d in (0, 1, 7))
        self.handle_value("down", d in (3, 4, 5))
        self.handle_value("left", d in (5, 6, 7))
        self.handle_value("right", d in (1, 2, 3))
        t = buf[n+8]
        self.handle_value("r1", (t & 2) != 0)
        self.handle_value("r2", (t & 8) != 0)
        self.handle_value("r3", (t & 128) != 0)
        self.handle_value("l1", (t & 1) != 0)
        self.handle_value("l2", (t & 4) != 0)
        self.handle_value("l3", (t & 64) != 0)
        self.handle_value("headphones", (info & 0x20) != 0, False)
        self.handle_value("microphone", (info & 0x40) != 0, False)
        self.handle_value("ext", (info & 0x80) != 0, False)

    def press(self, a=""):
        if self.locked:
            GLib.timeout_add(100, self.press, a)
            return
        self.locked = True
        self.handle_value(a, True, force=True)
        GLib.timeout_add(50, self.unpress, a)

    def unpress(self, a=""):
        self.locked = True
        self.handle_value(a, False, force=True)
        self.locked = False

    def scroll(self, t):
        request_sent = False
        x, y = [getattr(self, f"{t}{i}", 128) for i in ("x", "y")]
        for h, v in (("y", y), ("x", x)):
            v = self.analog_normalize(v) * self.scroll_sensitivity
            if v != 0:
                h = 0 if h == "y" else 1
                request_sent = True
                Pointer.pointer.axis_source(0)
                Pointer.pointer.axis(0, h, v)
                Pointer.pointer.frame()
                Pointer.pointer.axis_source(0)
                Pointer.pointer.axis_stop(0, h)
                Pointer.pointer.frame()
        return request_sent

    def mouse(self, t):
        request_sent = False
        x, y = [getattr(self, f"{t}{i}", 128) for i in ("x", "y")]
        motionx = self.analog_normalize(x) * self.mouse_sensitivity
        motiony = self.analog_normalize(y) * self.mouse_sensitivity
        if (motionx != 0 or motiony != 0):
            request_sent = True
            Pointer.pointer.motion(0, motionx, motiony)
            Pointer.pointer.frame()
        return request_sent

    def keyboard_handle(self, kb, name, v):
        if name == "lx": kb.move_x(self.analog_normalize(self.lx))
        if name == "ly": kb.move_y(self.analog_normalize(self.ly))
        if name == "rx": kb.move_x(self.analog_normalize(self.rx))
        if name == "ry": kb.move_y(self.analog_normalize(self.ry))
        if name == "cross": kb.confirm(v)
        if name == "circle": kb.cancel(v)
        if name == "square": self.send(Keyboard, "backspace", v)
        if name == "triangle": self.send(Keyboard, "space", v)
        if name == "l1": self.send(Keyboard, "left", v)
        if name == "r1": self.send(Keyboard, "right", v)
        if name == "r2":
            self.send(Keyboard, "enter", v)
            if not v: kb.close()
        if name == "l2": Task.invoke(kb.modifiers["Shift"].set_active, v)
        if name == "share" and v: Task.invoke(kb.modifiers["Ctrl"].set_active, not kb.modifiers["Ctrl"].get_active())
        if name == "options" and v: Task.invoke(kb.modifiers["Super"].set_active, not kb.modifiers["Super"].get_active())
        if name == "l3" and v: Task.invoke(kb.modifiers["Symbol"].set_active, not kb.modifiers["Symbol"].get_active())
        if name == "r3" and v: Task.invoke(kb.toggle_context)
        if name in ("up", "down", "left", "right"): kb.move_focus(name, v)
        if name == "touchpad" and v: kb.close()

    def send(self, cls, k, v): cls.send(key=k, hold=v, release=not v)

    @staticmethod
    def changed(self, name):
        name = name if isinstance(name, str) else name.get_name()
        v = getattr(self, name, False)
        if name in self.comboed:
            if not v: self.comboed.remove(name)
            return
        if name == "ps" and not v:
            self.desktop = not self.desktop
            return
        if getattr(Keyboard, "virtual_keyboard", None) and Keyboard.get_mapped(): return self.keyboard_handle(Keyboard, name, v)
        if not self.desktop and hasattr(self, "emulator"):
            self.emulator.handle(name, v)
            return
        if not self.desktop: return
        if WM.is_overview and getattr(Niri, "connection", None):
            if name in ("rx", "ry"):
                if getattr(self, "r_reseted", False):
                    if v > 128:
                        Niri.request("Action", { f"Focus{'Workspace' if 'y' in name else 'Column'}{'Down' if 'y' in name else 'Right'}": {} })
                    if 128 > v:
                        Niri.request("Action", { f"Focus{'Workspace' if 'y' in name else 'Column'}{'Up' if 'y' in name else 'Left'}": {} })
                setattr(self, "r_reseted", self.ry == 128 and self.rx == 128)
            elif name == "ly" and self.mouse("l"): Gdk.Display.get_default().flush()
        else:
            if name == "ry" and (self.mouse("l") or self.scroll("r")): Gdk.Display.get_default().flush()
        if name == "r3" and v and getattr(Niri, "connection", None): Niri.request("Action", { "ToggleOverview": {}})
        if name == "l3" and v: self.comboed.add("l3")
        if name == "cross":
            if getattr(self, "ps", False) and v:
                self.comboed.add("ps")
                self.comboed.add(name)
                call(i=PL_ID, m="Next")
            else:
                self.send(Pointer, "Left", v)
        if name == "circle":
            if getattr(self, "ps", False) and v:
                self.comboed.add("ps")
                self.comboed.add(name)
                call(i=PL_ID, m="Previous")
            else:
                self.send(Pointer, "Right", v)
        if name == "triangle":
            if getattr(self, "ps", False) and v:
                self.comboed.add("ps")
                self.comboed.add(name)
                call(i=PL_ID, m="PlayPause")
            else:
                self.send(Pointer, "Middle", v)
        if name == "square":
            if getattr(self, "ps", False) and v:
                self.comboed.add("ps")
                self.comboed.add(name)
                call(i=PL_ID, m="Shift")
            elif WM.is_overview and v and getattr(Niri, "connection", None): Niri.request("Action", { "CloseWindow": {} })
        if name == "r2":
            if getattr(self, "ps", False) and v:
                self.comboed.add("ps")
                self.comboed.add(name)
                Spawner("pactl set-sink-volume @DEFAULT_SINK@ +5%", detach=True)
            elif "l3" in self.comboed:
                self.send(Keyboard, "Ctrl", v)
                self.send(Keyboard, "W", v)
            elif not v:
                for v in (True, False):
                    self.send(Keyboard, "Ctrl", v)
                    self.send(Keyboard, "Tab", v)
        if name == "l2":
            if getattr(self, "ps", False) and v:
                self.comboed.add("ps")
                self.comboed.add(name)
                Spawner("pactl set-sink-volume @DEFAULT_SINK@ -5%", detach=True)
            elif "l3" in self.comboed:
                self.send(Keyboard, "Ctrl", v)
                self.send(Keyboard, "Shift", v)
                self.send(Keyboard, "T", v)
            elif not v:
                for v in (True, False):
                    self.send(Keyboard, "Ctrl", v)
                    self.send(Keyboard, "Shift", v)
                    self.send(Keyboard, "Tab", v)
        if name == "r1":
            if getattr(self, "ps", False) and v:
                self.comboed.add("ps")
                self.comboed.add(name)
                call(i=PL_ID, m="Forward")
            elif v: Pointer.send("EXTRA")
        if name == "l1":
            if getattr(self, "ps", False) and v:
                self.comboed.add("ps")
                self.comboed.add(name)
                call(i=PL_ID, m="Backward")
            elif v and Pointer: Pointer.send("SIDE")
        if name in ("up", "down", "left", "right"):
            if WM.is_overview and v and getattr(Niri, "connection", None):
                self.comboed.add(name)
                Niri.request("Action", { f"Focus{'Workspace' if name in ('up', 'down') else 'Column'}{name.title()}": {} })
            elif getattr(self, "r2", False) and name in ("up", "down"):
                self.comboed.add("r2")
                self.send(Keyboard, "Home" if name == "up" else "End", v)
            elif getattr(self, "l2", False) and name in ("up", "down"):
                self.comboed.add("l2")
                self.send(Keyboard, f"Page{name.title()}", v)
            else: self.send(Keyboard, name, v)
        if name == "touchpad" and v: Task.invoke(Keyboard.do)
        if name == "share" and v:
            Task.invoke(Settings.set_visible_child_name, "Controllers")
            Task.invoke(Settings.do)
        if name == "options" and v: Task.invoke(Apps.do)

    def handle_value(self, name, value, g=True, force=False):
        v = getattr(self, name, None)
        if v != value:
            setattr(self, name, value)
            if g and v != None: return self.__class__.changed(self, name)
        if force: return self.__class__.changed(self, name)

    @staticmethod
    def analog_normalize(v): return max(-1.0, min(1.0, (v - 128) / 128))

    def remove(self):
        self.type = "none"
        self.desktop = self.emulate_xbox_gamepad = False
        self.grabbed = False
        if hasattr(self, "fd"): del self.fd
        self.audio_output = "None"
        self.__class__.list.remove(self)

Controller.list = List(Controller, unique="addr", static=True)

class ControllerItem(ListItem):
    led_row = GObject.Property(type=ColorRow)
    emulate_row = GObject.Property(type=Adw.SwitchRow)
    audio_output_row = GObject.Property(type=ToggleGroupRow)
    def __init__(self):
        super().__init__(child=Adw.PreferencesGroup())
        self.led_row = ColorRow(title="LED", with_alpha=False)
        self.emulate_row = Adw.SwitchRow(title="Emulate Xbox Gamepad")
        self.audio_output_row = ToggleGroupRow(title="Audio Output", toggles=[Adw.Toggle(tooltip=a, icon_name=b + "-symbolic", name=a) for a, b in (("Speakers", "audio-speakers"), ("Headset", "audio-headset"), ("None", "audio-volume-muted"))])
        self.audio_output_row.active = "None"
        for i in (self.led_row, self.emulate_row, self.audio_output_row): self.get_child().add(i)
        for n, g in (("volume", ("volume headphones", "volume microphone", "volume speakers")), ("rumble", ("weak rumble", "strong rumble"))):
            e = Adw.ExpanderRow(title=n.title())
            for i in g:
                r = ScaleRow(title=i.replace(n, "").strip().title())
                p = f"{i.replace(' ', '_')}"
                setattr(self, p, r)
                e.add_row(r)
            self.get_child().add(e)
        self.battery_button = Button(callback=self.__class__.disconnect, css_classes=["flat", "circular"], bindings=[(None, "icon-name", None, "tooltip-text", None, self.__class__.battery_tooltip_bind)])
        self.get_child().set_header_suffix(self.battery_button)

    @staticmethod
    def disconnect(b):
        self = b.get_ancestor(ControllerItem)
        if self.item:
            if self.item.type == "bluetooth": Spawner(f"bluetoothctl disconnect {self.item.addr}", detach=True)
            self.item.remove()

    def bind(self):
        self.bindings.append(self.item.bind_property("addr", self.get_child(), "title", DEFAULT_BIND))
        self.bindings.append(self.item.bind_property("rgb", self.led_row, "rgba", SYNC_BIND))
        self.bindings.append(self.item.bind_property("emulate-xbox-gamepad", self.emulate_row, "active", SYNC_BIND))
        self.bindings.append(self.item.bind_property("type", self.audio_output_row, "visible", DEFAULT_BIND, self.__class__.bluetooth_bind))
        self.bindings.append(self.item.bind_property("audio-output", self.audio_output_row, "active", SYNC_BIND))
        self.bindings.append(self.item.bind_property("type", self.battery_button, "visible", DEFAULT_BIND, self.__class__.bluetooth_bind))
        self.bindings.append(self.item.bind_property("battery", self.battery_button, "icon-name", DEFAULT_BIND, self.__class__.battery_icon_bind))
        for i in ("volume_headphones", "volume_microphone", "volume_speakers", "weak_rumble", "strong_rumble"): self.bindings.append(self.item.bind_property(i.replace("_", "-"), getattr(self, i), "value", SYNC_BIND))


    @staticmethod
    def bluetooth_bind(b, v): return v == "bluetooth"

    @staticmethod
    def battery_tooltip_bind(b, v): return v.replace("-symbolic", "").replace("battery-", "").replace("level-", "").replace("-", " ").title() if v else ""

    @staticmethod
    def battery_icon_bind(b, v):
        v = "full" if v == 10 else ("level-" + str(v) + "0")
        if b.get_property("source").charging:
            v += "-plugged-in" if b.get_property("source").type == "usb" else f"-charg{'ed' if v == 'full' else 'ing'}"
        v = "battery-" + v.replace("full-plugged", "level-100-plugged") + "-symbolic"
        return v

class EventCodes:
    @classmethod
    def build(cls):
        cls._codes = {}

        def add(start, names): cls._codes.update({name: start + i for i, name in enumerate(names.split())})
        def values(**kwargs): cls._codes.update(kwargs)
        def sequence(prefix, start, count, offset=1): cls._codes.update({f"{prefix}{i + offset}": start + i for i in range(count)})
        def aliases(**kwargs): cls._codes.update({alias: cls._codes[target] for alias, target in kwargs.items()})
        def limits(prefix, maximum): values(**{f"{prefix}_MAX": maximum, f"{prefix}_CNT": maximum + 1})

        add(0, "INPUT_PROP_POINTER INPUT_PROP_DIRECT INPUT_PROP_BUTTONPAD INPUT_PROP_SEMI_MT INPUT_PROP_TOPBUTTONPAD INPUT_PROP_POINTING_STICK INPUT_PROP_ACCELEROMETER INPUT_PROP_PRESSUREPAD")
        limits("INPUT_PROP", 0x1f)
        values(EV_SYN=0, EV_KEY=1, EV_REL=2, EV_ABS=3, EV_MSC=4, EV_SW=5, EV_LED=0x11, EV_SND=0x12, EV_REP=0x14, EV_FF=0x15, EV_PWR=0x16, EV_FF_STATUS=0x17)
        limits("EV", 0x1f)
        add(0, "SYN_REPORT SYN_CONFIG SYN_MT_REPORT SYN_DROPPED")
        limits("SYN", 0xf)
        add(0, "KEY_RESERVED")
        add(1, "KEY_ESC KEY_1 KEY_2 KEY_3 KEY_4 KEY_5 KEY_6 KEY_7 KEY_8 KEY_9 KEY_0 KEY_MINUS KEY_EQUAL KEY_BACKSPACE KEY_TAB KEY_Q KEY_W KEY_E KEY_R KEY_T KEY_Y KEY_U KEY_I KEY_O KEY_P KEY_LEFTBRACE KEY_RIGHTBRACE KEY_ENTER KEY_LEFTCTRL KEY_A KEY_S KEY_D KEY_F KEY_G KEY_H KEY_J KEY_K KEY_L KEY_SEMICOLON KEY_APOSTROPHE KEY_GRAVE KEY_LEFTSHIFT KEY_BACKSLASH KEY_Z KEY_X KEY_C KEY_V KEY_B KEY_N KEY_M KEY_COMMA KEY_DOT KEY_SLASH KEY_RIGHTSHIFT KEY_KPASTERISK KEY_LEFTALT KEY_SPACE KEY_CAPSLOCK")
        sequence("KEY_F", 59, 10)
        add(69, "KEY_NUMLOCK KEY_SCROLLLOCK KEY_KP7 KEY_KP8 KEY_KP9 KEY_KPMINUS KEY_KP4 KEY_KP5 KEY_KP6 KEY_KPPLUS KEY_KP1 KEY_KP2 KEY_KP3 KEY_KP0 KEY_KPDOT")
        add(85, "KEY_ZENKAKUHANKAKU KEY_102ND KEY_F11 KEY_F12 KEY_RO KEY_KATAKANA KEY_HIRAGANA KEY_HENKAN KEY_KATAKANAHIRAGANA KEY_MUHENKAN KEY_KPJPCOMMA KEY_KPENTER KEY_RIGHTCTRL KEY_KPSLASH KEY_SYSRQ KEY_RIGHTALT KEY_LINEFEED KEY_HOME KEY_UP KEY_PAGEUP KEY_LEFT KEY_RIGHT KEY_END KEY_DOWN KEY_PAGEDOWN KEY_INSERT KEY_DELETE KEY_MACRO KEY_MUTE KEY_VOLUMEDOWN KEY_VOLUMEUP KEY_POWER KEY_KPEQUAL KEY_KPPLUSMINUS KEY_PAUSE KEY_SCALE")
        add(121, "KEY_KPCOMMA KEY_HANGEUL KEY_HANJA KEY_YEN KEY_LEFTMETA KEY_RIGHTMETA KEY_COMPOSE")
        add(128, "KEY_STOP KEY_AGAIN KEY_PROPS KEY_UNDO KEY_FRONT KEY_COPY KEY_OPEN KEY_PASTE KEY_FIND KEY_CUT KEY_HELP KEY_MENU KEY_CALC KEY_SETUP KEY_SLEEP KEY_WAKEUP KEY_FILE KEY_SENDFILE KEY_DELETEFILE KEY_XFER KEY_PROG1 KEY_PROG2 KEY_WWW KEY_MSDOS KEY_COFFEE KEY_ROTATE_DISPLAY KEY_CYCLEWINDOWS KEY_MAIL KEY_BOOKMARKS KEY_COMPUTER KEY_BACK KEY_FORWARD KEY_CLOSECD KEY_EJECTCD KEY_EJECTCLOSECD KEY_NEXTSONG KEY_PLAYPAUSE KEY_PREVIOUSSONG KEY_STOPCD KEY_RECORD KEY_REWIND KEY_PHONE KEY_ISO KEY_CONFIG KEY_HOMEPAGE KEY_REFRESH KEY_EXIT KEY_MOVE KEY_EDIT KEY_SCROLLUP KEY_SCROLLDOWN KEY_KPLEFTPAREN KEY_KPRIGHTPAREN KEY_NEW KEY_REDO")
        sequence("KEY_F", 183, 12, 13)
        values(**dict(zip("KEY_PLAYCD KEY_PAUSECD KEY_PROG3 KEY_PROG4 KEY_ALL_APPLICATIONS KEY_SUSPEND KEY_CLOSE KEY_PLAY KEY_FASTFORWARD KEY_BASSBOOST KEY_PRINT KEY_HP KEY_CAMERA KEY_SOUND KEY_QUESTION KEY_EMAIL KEY_CHAT KEY_SEARCH KEY_CONNECT KEY_FINANCE KEY_SPORT KEY_SHOP KEY_ALTERASE KEY_CANCEL KEY_BRIGHTNESSDOWN KEY_BRIGHTNESSUP KEY_MEDIA KEY_SWITCHVIDEOMODE KEY_KBDILLUMTOGGLE KEY_KBDILLUMDOWN KEY_KBDILLUMUP KEY_SEND KEY_REPLY KEY_FORWARDMAIL KEY_SAVE KEY_DOCUMENTS KEY_BATTERY KEY_BLUETOOTH KEY_WLAN KEY_UWB KEY_UNKNOWN KEY_VIDEO_NEXT KEY_VIDEO_PREV KEY_BRIGHTNESS_CYCLE KEY_BRIGHTNESS_AUTO KEY_DISPLAY_OFF KEY_WWAN KEY_RFKILL KEY_MICMUTE".split(), range(200, 249))))
        sequence("BTN_", 0x100, 10, 0)
        add(0x110, "BTN_MOUSE BTN_RIGHT BTN_MIDDLE BTN_SIDE BTN_EXTRA BTN_FORWARD BTN_BACK BTN_TASK")
        add(0x120, "BTN_JOYSTICK BTN_THUMB BTN_THUMB2 BTN_TOP BTN_TOP2 BTN_PINKIE BTN_BASE BTN_BASE2 BTN_BASE3 BTN_BASE4 BTN_BASE5 BTN_BASE6")
        values(BTN_DEAD=0x12f)
        add(0x130, "BTN_GAMEPAD BTN_EAST BTN_C BTN_NORTH BTN_WEST BTN_Z BTN_TL BTN_TR BTN_TL2 BTN_TR2 BTN_SELECT BTN_START BTN_MODE BTN_THUMBL BTN_THUMBR")
        add(0x140, "BTN_DIGI BTN_TOOL_RUBBER BTN_TOOL_BRUSH BTN_TOOL_PENCIL BTN_TOOL_AIRBRUSH BTN_TOOL_FINGER BTN_TOOL_MOUSE BTN_TOOL_LENS BTN_TOOL_QUINTTAP BTN_STYLUS3 BTN_TOUCH BTN_STYLUS BTN_STYLUS2 BTN_TOOL_DOUBLETAP BTN_TOOL_TRIPLETAP BTN_TOOL_QUADTAP")
        add(0x150, "BTN_WHEEL BTN_GEAR_UP")
        values(KEY_HANGUEL=122, KEY_SCREENLOCK=152, KEY_DIRECTION=153, KEY_DASHBOARD=204, KEY_WIMAX=246, KEY_BRIGHTNESS_ZERO=244, KEY_ZOOM=0x174, KEY_SCREEN=0x177, KEY_BRIGHTNESS_TOGGLE=0x1af, BTN_A=0x130, BTN_B=0x131, BTN_X=0x133, BTN_Y=0x134, BTN_TRIGGER=0x120, BTN_TOOL_PEN=0x140, BTN_GEAR_DOWN=0x150, SW_RADIO=3)
        add(0x160, "KEY_OK KEY_SELECT KEY_GOTO KEY_CLEAR KEY_POWER2 KEY_OPTION KEY_INFO KEY_TIME KEY_VENDOR KEY_ARCHIVE KEY_PROGRAM KEY_CHANNEL KEY_FAVORITES KEY_EPG KEY_PVR KEY_MHP KEY_LANGUAGE KEY_TITLE KEY_SUBTITLE KEY_ANGLE KEY_FULL_SCREEN KEY_MODE KEY_KEYBOARD KEY_ASPECT_RATIO KEY_PC KEY_TV KEY_TV2 KEY_VCR KEY_VCR2 KEY_SAT KEY_SAT2 KEY_CD KEY_TAPE KEY_RADIO KEY_TUNER KEY_PLAYER KEY_TEXT KEY_DVD KEY_AUX KEY_MP3 KEY_AUDIO KEY_VIDEO KEY_DIRECTORY KEY_LIST KEY_MEMO KEY_CALENDAR KEY_RED KEY_GREEN KEY_YELLOW KEY_BLUE KEY_CHANNELUP KEY_CHANNELDOWN KEY_FIRST KEY_LAST KEY_AB KEY_NEXT KEY_RESTART KEY_SLOW KEY_SHUFFLE KEY_BREAK KEY_PREVIOUS KEY_DIGITS KEY_TEEN KEY_TWEN")
        add(0x1a0, "KEY_VIDEOPHONE KEY_GAMES KEY_ZOOMIN KEY_ZOOMOUT KEY_ZOOMRESET KEY_WORDPROCESSOR KEY_EDITOR KEY_SPREADSHEET KEY_GRAPHICSEDITOR KEY_PRESENTATION KEY_DATABASE KEY_NEWS KEY_VOICEMAIL KEY_ADDRESSBOOK KEY_MESSENGER KEY_DISPLAYTOGGLE KEY_SPELLCHECK KEY_LOGOFF KEY_DOLLAR KEY_EURO KEY_FRAMEBACK KEY_FRAMEFORWARD KEY_CONTEXT_MENU KEY_MEDIA_REPEAT KEY_10CHANNELSUP KEY_10CHANNELSDOWN KEY_IMAGES")
        values(KEY_NOTIFICATION_CENTER=0x1bc, KEY_PICKUP_PHONE=0x1bd, KEY_HANGUP_PHONE=0x1be, KEY_LINK_PHONE=0x1bf)
        add(0x1c0, "KEY_DEL_EOL KEY_DEL_EOS KEY_INS_LINE KEY_DEL_LINE")
        add(0x1d0, "KEY_FN KEY_FN_ESC KEY_FN_F1 KEY_FN_F2 KEY_FN_F3 KEY_FN_F4 KEY_FN_F5 KEY_FN_F6 KEY_FN_F7 KEY_FN_F8 KEY_FN_F9 KEY_FN_F10 KEY_FN_F11 KEY_FN_F12 KEY_FN_1 KEY_FN_2 KEY_FN_D KEY_FN_E KEY_FN_F KEY_FN_S KEY_FN_B KEY_FN_RIGHT_SHIFT")
        sequence("KEY_BRL_DOT", 0x1f1, 10, 1)
        sequence("KEY_NUMERIC_", 0x200, 10, 0)
        add(0x20a, "KEY_NUMERIC_STAR KEY_NUMERIC_POUND KEY_NUMERIC_A KEY_NUMERIC_B KEY_NUMERIC_C KEY_NUMERIC_D")
        values(KEY_CAMERA_FOCUS=0x210, KEY_WPS_BUTTON=0x211, KEY_TOUCHPAD_TOGGLE=0x212, KEY_TOUCHPAD_ON=0x213, KEY_TOUCHPAD_OFF=0x214, KEY_CAMERA_ZOOMIN=0x215, KEY_CAMERA_ZOOMOUT=0x216, KEY_CAMERA_UP=0x217, KEY_CAMERA_DOWN=0x218, KEY_CAMERA_LEFT=0x219, KEY_CAMERA_RIGHT=0x21a, KEY_ATTENDANT_ON=0x21b, KEY_ATTENDANT_OFF=0x21c, KEY_ATTENDANT_TOGGLE=0x21d, KEY_LIGHTS_TOGGLE=0x21e)
        add(0x220, "BTN_DPAD_UP BTN_DPAD_DOWN BTN_DPAD_LEFT BTN_DPAD_RIGHT BTN_GRIPL BTN_GRIPR BTN_GRIPL2 BTN_GRIPR2")
        values(KEY_ALS_TOGGLE=0x230, KEY_ROTATE_LOCK_TOGGLE=0x231, KEY_REFRESH_RATE_TOGGLE=0x232)
        add(0x240, "KEY_BUTTONCONFIG KEY_TASKMANAGER KEY_JOURNAL KEY_CONTROLPANEL KEY_APPSELECT KEY_SCREENSAVER KEY_VOICECOMMAND KEY_ASSISTANT KEY_KBD_LAYOUT_NEXT KEY_EMOJI_PICKER KEY_DICTATE KEY_CAMERA_ACCESS_ENABLE KEY_CAMERA_ACCESS_DISABLE KEY_CAMERA_ACCESS_TOGGLE KEY_ACCESSIBILITY KEY_DO_NOT_DISTURB KEY_BRIGHTNESS_MIN KEY_BRIGHTNESS_MAX KEY_EPRIVACY_SCREEN_ON KEY_EPRIVACY_SCREEN_OFF KEY_ACTION_ON_SELECTION KEY_CONTEXTUAL_INSERT KEY_CONTEXTUAL_QUERY")

        add(0x260, "KEY_KBDINPUTASSIST_PREV KEY_KBDINPUTASSIST_NEXT KEY_KBDINPUTASSIST_PREVGROUP KEY_KBDINPUTASSIST_NEXTGROUP KEY_KBDINPUTASSIST_ACCEPT KEY_KBDINPUTASSIST_CANCEL KEY_RIGHT_UP KEY_RIGHT_DOWN KEY_LEFT_UP KEY_LEFT_DOWN KEY_ROOT_MENU KEY_MEDIA_TOP_MENU KEY_NUMERIC_11 KEY_NUMERIC_12 KEY_AUDIO_DESC KEY_3D_MODE KEY_NEXT_FAVORITE KEY_STOP_RECORD KEY_PAUSE_RECORD KEY_VOD KEY_UNMUTE KEY_FASTREVERSE KEY_SLOWREVERSE KEY_DATA KEY_ONSCREEN_KEYBOARD KEY_PRIVACY_SCREEN_TOGGLE KEY_SELECTIVE_SCREENSHOT KEY_NEXT_ELEMENT KEY_PREVIOUS_ELEMENT KEY_AUTOPILOT_ENGAGE_TOGGLE KEY_MARK_WAYPOINT KEY_SOS KEY_NAV_CHART KEY_FISHING_CHART KEY_SINGLE_RANGE_RADAR KEY_DUAL_RANGE_RADAR KEY_RADAR_OVERLAY KEY_TRADITIONAL_SONAR KEY_CLEARVU_SONAR KEY_SIDEVU_SONAR KEY_NAV_INFO KEY_BRIGHTNESS_MENU")

        sequence("KEY_MACRO", 0x290, 30)
        add(0x2b0, "KEY_MACRO_RECORD_START KEY_MACRO_RECORD_STOP KEY_MACRO_PRESET_CYCLE KEY_MACRO_PRESET1 KEY_MACRO_PRESET2 KEY_MACRO_PRESET3")
        add(0x2b8, "KEY_KBD_LCD_MENU1 KEY_KBD_LCD_MENU2 KEY_KBD_LCD_MENU3 KEY_KBD_LCD_MENU4 KEY_KBD_LCD_MENU5")
        values(KEY_PERFORMANCE=0x2bd)
        sequence("BTN_TRIGGER_HAPPY", 0x2c0, 40)
        values(KEY_MIN_INTERESTING=113, KEY_MAX=0x2ff, KEY_CNT=0x300)
        add(0, "REL_X REL_Y REL_Z REL_RX REL_RY REL_RZ REL_HWHEEL REL_DIAL REL_WHEEL REL_MISC")
        values(REL_RESERVED=0x0a, REL_WHEEL_HI_RES=0x0b, REL_HWHEEL_HI_RES=0x0c)
        limits("REL", 0x0f)
        add(0, "ABS_X ABS_Y ABS_Z ABS_RX ABS_RY ABS_RZ ABS_THROTTLE ABS_RUDDER ABS_WHEEL ABS_GAS ABS_BRAKE")
        add(0x10, "ABS_HAT0X ABS_HAT0Y ABS_HAT1X ABS_HAT1Y ABS_HAT2X ABS_HAT2Y ABS_HAT3X ABS_HAT3Y ABS_PRESSURE ABS_DISTANCE ABS_TILT_X ABS_TILT_Y ABS_TOOL_WIDTH")
        values(ABS_VOLUME=0x20, ABS_PROFILE=0x21, ABS_SND_PROFILE=0x22, ABS_MISC=0x28, ABS_RESERVED=0x2e)
        add(0x2f, "ABS_MT_SLOT ABS_MT_TOUCH_MAJOR ABS_MT_TOUCH_MINOR ABS_MT_WIDTH_MAJOR ABS_MT_WIDTH_MINOR ABS_MT_ORIENTATION ABS_MT_POSITION_X ABS_MT_POSITION_Y ABS_MT_TOOL_TYPE ABS_MT_BLOB_ID ABS_MT_TRACKING_ID ABS_MT_PRESSURE ABS_MT_DISTANCE ABS_MT_TOOL_X ABS_MT_TOOL_Y")
        limits("ABS", 0x3f)
        add(0, "SW_LID SW_TABLET_MODE SW_HEADPHONE_INSERT SW_RFKILL_ALL SW_MICROPHONE_INSERT SW_DOCK SW_LINEOUT_INSERT SW_JACK_PHYSICAL_INSERT SW_VIDEOOUT_INSERT SW_CAMERA_LENS_COVER SW_KEYPAD_SLIDE SW_FRONT_PROXIMITY SW_ROTATE_LOCK SW_LINEIN_INSERT SW_MUTE_DEVICE SW_PEN_INSERTED SW_MACHINE_COVER SW_USB_INSERT")
        limits("SW", 0x11)
        add(0, "MSC_SERIAL MSC_PULSELED MSC_GESTURE MSC_RAW MSC_SCAN MSC_TIMESTAMP")
        limits("MSC", 7)
        add(0, "LED_NUML LED_CAPSL LED_SCROLLL LED_COMPOSE LED_KANA LED_SLEEP LED_SUSPEND LED_MUTE LED_MISC LED_MAIL LED_CHARGING")
        limits("LED", 0x0f)
        add(0, "REP_DELAY REP_PERIOD")
        limits("REP", 1)
        add(0, "SND_CLICK SND_BELL SND_TONE")
        limits("SND", 7)
        add(0, "SND_PROFILE_SILENT SND_PROFILE_VIBRATE SND_PROFILE_RING")
        aliases(KEY_ALL_APPLICATIONS="KEY_DASHBOARD", KEY_ZOOM="KEY_FULL_SCREEN", KEY_SCREEN="KEY_ASPECT_RATIO", KEY_BRIGHTNESS_TOGGLE="KEY_DISPLAYTOGGLE", KEY_ROTATE_DISPLAY="KEY_DIRECTION", KEY_WIMAX="KEY_WWAN", KEY_BRIGHTNESS_ZERO="KEY_BRIGHTNESS_AUTO", BTN_MISC="BTN_0", BTN_LEFT="BTN_MOUSE", BTN_TRIGGER="BTN_JOYSTICK", BTN_TOOL_PEN="BTN_DIGI", BTN_GEAR_DOWN="BTN_WHEEL", BTN_TRIGGER_HAPPY="BTN_TRIGGER_HAPPY1", BTN_SOUTH="BTN_A", KEY_MACRO="KEY_MACRO")

    @classmethod
    def get_codes(cls):
        if getattr(cls, "codes", False): return
        cls.build()
        cls.codes = cls._codes

class Pointer(EventCodes):
    aliases = {}
    def __init__(self):
        global Pointer
        Pointer = self
        super().__init__()
        p = "zwlr_virtual_pointer_manager_v1"
        vp = p.replace("_manager", "")
        WlInterface(vp, version=2, requests=[("motion", "uff"), ("motion_absolute", "uuuuu"), ("button", "uuu"), ("axis", "uuf"), ("frame", ""), ("axis_source", "u"), ("axis_stop", "uu"), ("axis_discrete", "uufi"), ("destroy", "")])
        self.__class__.interface = WlInterface(p, version=2, requests=[("create_virtual_pointer", "?on", WlInterface.types("seat", vp)), ("destroy", ""), ("create_virtual_pointer_with_output", "?o?on", WlInterface.types("seat", "output", vp))])
        self.sync()

    @classmethod
    def sync(cls):
        if Settings.virtual_pointer:
            if not getattr(cls, "pointer", None):
                point_manager = Wayland.bind(cls.interface)
                if point_manager:
                    cls.pointer = point_manager.create_virtual_pointer()
                    point_manager.destroy()
        elif getattr(cls, "pointer", None):
            cls.pointer.destroy()
            del cls.pointer

    @classmethod
    def get_codes(cls):
        if not getattr(cls, "codes", None):
            super().get_codes()
            cls.codes = dict((i.split("BTN_", 1)[-1], v) for i, v in cls.codes.items() if i.startswith("BTN_"))

    @staticmethod
    def alias(k):
        for a, v in Pointer.aliases.items():
            if k.lower() == a:
                k = v
        return k

    @staticmethod
    def send(key="", hold=True, release=True):
        ok = key
        Pointer.get_codes()
        if ok in Pointer.codes:
            n = ok
        else:
            n = Pointer.alias(ok).upper()
        key = Pointer.codes.get(n, None)
        if key == None: return print("Pointer:", ok, "not in codes")
        if not getattr(Pointer, "pointer", None): return
        for n in range(2):
            if n == 0 and hold or n == 1 and release:
                Pointer.pointer.button(0, key, int(hold if n == 0 else not release))
                Pointer.pointer.frame()
                Gdk.Display.get_default().flush()

    @staticmethod
    def scroll(x=0, y=0):
        request_sent = False
        for h, v in (("y", y), ("x", x)):
            if v != 0:
                h = 0 if h == "y" else 1
                request_sent = True
                Pointer.pointer.axis_source(0)
                Pointer.pointer.axis(0, h, v)
                Pointer.pointer.frame()
                Pointer.pointer.axis_source(0)
                Pointer.pointer.axis_stop(0, h)
                Pointer.pointer.frame()
        if request_sent: Gdk.Display.get_default().flush()

    @staticmethod
    def mouse(x=0, y=0):
        if (x != 0 or y != 0):
            Pointer.pointer.motion(0, x, y)
            Pointer.pointer.frame()
            Gdk.Display.get_default().flush()

class Key(Gtk.ToggleButton):
    def __init__(self, l="", name="Key", **kwargs):
        super().__init__(hexpand=True, name=name, **kwargs)
        if l.endswith("-symbolic"):
            self.set_icon_name(l)
            self.set_tooltip_text(self.get_name())
        else: self.set_label(l)
        for i in ("key", "flat"): self.add_css_class(i)

class MaskKey(Key):
    def __init__(self, l="", name="MaskKey", **kwargs):
        Key.__init__(self, l=l, name=name, **kwargs)
        self.add_css_class("modifier")
        self.connect("notify::active", self.__class__.mask_update)

    @staticmethod
    def do_mask_update(keyboard):
        current = 0
        for k, i in keyboard.modifiers.items():
            if not k in Keyboard.modifiers: continue
            if i.get_active():
                current = current | Keyboard._modifiers[i.get_name()]
                Keyboard.send(key=i.get_name(), hold=True, release=False)
                i.down = True
            elif getattr(i, "down", False):
                i.down = False
                Keyboard.send(key=i.get_name(), hold=False, release=True)
        Keyboard.virtual_keyboard.modifiers(current, 0, 0, 0)

    @staticmethod
    def mask_update(w, p=None):
        k = w.get_name()
        s = w.get_active()
        kb = w.get_root()
        MaskKey.do_mask_update(kb)
        for i in w.get_root().keys.values():
            c = i.get_name()
            t = False
            if c in Keyboard.masks_transform["Shift"]:
                if kb.modifiers["Shift"].get_active():
                    c = Keyboard.masks_transform["Shift"][c]
                t = True
            if c in Keyboard.masks_transform["Symbol"]:
                if kb.modifiers["Symbol"].get_active():
                    c = Keyboard.masks_transform["Symbol"][c]
                t = True
            if t: i.set_label(c)

class Keyboard(EventCodes, LayerShell):
    aliases = { "ctrl": "leftctrl", "super": "leftmeta", "shift": "leftshift", "alt": "leftalt", ",": "comma", ".": "dot", "-": "minus", "/": "slash", "\\": "backslash", ";": "semicolon", "=": "kpequal", "'": "apostrophe", "[": "leftbrace", "]": "rightbrace"}

    _modifiers = {
        "Shift": 0x00000001,
        "Ctrl": 0x00000004,
        "Alt": 0x00000008,
        "AltGr": 0x00000080,
        "Super": 0x00000040,
    }

    masks_transform = {
        "Shift": dict((i.lower(), i) for i in ascii_uppercase),
        "Symbol": {
            "q": "1", "w": "2", "e": "3", "r": "4", "t": "5", "y": "6", "u": "7", "i": "8", "o": "9", "p": "0",
            "Q": "@", "W": "!", "E": "#", "R": "$", "T": "%", "Y": "¨", "U": "&", "I": "*", "O": "(", "P": ")",
            "a": "/", "s": "\\", "d": ";", "f": "-", "g": "=", "k": "[", "l": "]",
            "A": "?", "S": "|", "D": ":", "F": "_", "G": "+", "K": "{", "L": "}",
        }
    }

    rows = GObject.Property(type=Gtk.Box)
    context = GObject.Property(type=Gtk.PopoverMenu)
    has_hover = GObject.Property(type=bool, default=False)

    @GObject.Property(type=int, default=0, minimum=0)
    def x(self): return getattr(self, "_x", 0)

    @x.setter
    def x(self, value):
        av = self.get_av("width")
        self._x = max(min(av, value), 0)
        l = layer_shell
        if l: l.set_margin(self, l.Edge.RIGHT, max(min(av, av - value), 0))
        DataSetting["Keyboard Position X"] = self._x

    @GObject.Property(type=int, default=0, minimum=0)
    def y(self): return getattr(self, "_y", 0)

    @y.setter
    def y(self, value):
        av = self.get_av("height")
        self._y = max(min(av, value), 0)
        l = layer_shell
        if l: l.set_margin(self, l.Edge.BOTTOM, max(min(av, av - value), 0))
        DataSetting["Keyboard Position Y"] = self._y

    def __init__(self):
        global Keyboard
        Keyboard = self
        keyboard_backend = "zwp_virtual_keyboard_manager_v1"
        vkb = keyboard_backend.replace("_manager", "")
        WlInterface(vkb, requests=[("keymap", "uhu"), ("key", "uuu"), ("modifiers", "uuuu"), ("destroy", "")])
        self.__class__.keyboard_interface = WlInterface(keyboard_backend, requests=[("create_virtual_keyboard", "on", WlInterface.types("seat", vkb))])

        input_backend = "zwp_input_method_manager_v2"
        ipm = input_backend.replace("_manager", "")
        ipp = input_backend.replace("method_manager", "popup_surface")
        ipkg = input_backend.replace("manager", "keyboard_grab")
        WlInterface(ipp, requests=[("destroy", "")], events=[("text_input_rectangle", "iiii")])
        WlInterface(ipkg, requests=[("release", "")], events=[("keymap", "uhu"), ("key", "uuuu"), ("modifiers", "uuuuu"), ("repeat_info", "ii")])
        WlInterface(ipm, requests=[("commit_string", "s"), ("set_preedit_string", "sii"), ("delete_surrounding_text", "uu"), ("commit", "u"), ("get_input_popup_surface", "no", WlInterface.types(ipp, "surface")), ("grab_keyboard", "n",  WlInterface.types(ipkg)), ("destroy", "")], events=[("activate", ""), ("deactivate", ""), ("surrounding_text", "suu"), ("text_change_cause", "u"), ("content_type", "uu"), ("done", ""), ("unavailable", "")])
        self.__class__.input_interface = WlInterface(input_backend, requests=[("get_input_method", "on", WlInterface.types("seat", ipm)), ("destroy", "")])

        text_backend = "zwp_text_input_manager_v3"
        tip = text_backend.replace("_manager", "")
        WlInterface(tip, requests=[("destroy", ""), ("enable", ""), ("disable", ""), ("set_surrounding_text", "sii"), ("set_text_change_cause", "u"), ("set_content_type", "uu"), ("set_cursor_rectangle", "iiii"), ("commit", "")], events=[("enter", "o", WlInterface.types("surface")), ("leave", "o", WlInterface.types("surface")), ("preedit_string", "?sii"), ("commit_string", "?s"), ("delete_surrounding_text", "uu"), ("done", "u")])
        self.__class__.text_interface = WlInterface(text_backend, requests=[("destroy", ""), ("get_text_input", "no", WlInterface.types(tip, "seat"))])
        super().__init__(layer="OVERLAY", anchor=(False, True, False, True), margin=(0, 0, 0, 0), target=True)
        m = Menu()
        it = Gio.MenuItem.new("move", "move")
        it.set_attribute_value("custom", get_variant("move"))
        m.append_item(it)
        self.context = Gtk.PopoverMenu(has_arrow=False, menu_model=Menu({"Show Keyboard on Demand": "win.showk", "Hide Keyboard on Demand": "win.hidek", "!b": m}))
        move = Gtk.Box(css_name="move")
        b = [Button(css_classes=["flat", "circular"], halign=Gtk.Align.START, label=i, callback=self.__class__.move) for i in ("←", "→", "↓", "↑")]
        for i in b: move.append(i)
        move.append(Button(css_classes=["flat", "circular"], halign=Gtk.Align.END, hexpand=True, icon_name="window-close-symbolic", tooltip_text="Close", callback=self.__class__.close_button))
        self.context.add_child(move, "move")
        for i in ("Show", "Hide"): setattr(self, f"{i.lower()}k", App.default.data.persist_action(self, f"{i.lower()}k", (f"{i} Keyboard on Demand", False), "Settings", "Value", "Key = ?", (f"{i} Keyboard on Demand",)))
        self.get_codes()
        Keyboard.masks_transform["Shift"][","] = "<"
        Keyboard.masks_transform["Shift"]["."] = ">"
        self.keys = {}
        self.add_css_class("view")
        self.set_properties(focus_on_click=False, default_height=-1, default_width=-1, width_request=0, height_request=0, title=self.__class__.__name__)
        i = self.get_first_child()
        while i:
            i.set_focus_on_click(False)
            i = i.get_first_child()
        self.rows = Gtk.Box(css_name="rows", homogeneous=True, orientation=Gtk.Orientation.VERTICAL)
        self.modifiers = {}
        for a, b in (("Shift", "arrow5-up-symbolic"), ("Super", "Super"), ("Ctrl", "Ctrl"), ("Alt", "Alt"), ("Symbol", "junk-symbolic")):
            self.modifiers[a] = MaskKey(b, name=a)
        for row in [[Key("⎋", "Esc"), list("qwertyuiop"), Key("entry-clear-outline-symbolic", "Backspace")],
                    [Key("horizontal-arrows-symbolic", "Tab"), list("asdfghjkl"), Key("arrow-turn-down-left-symbolic", "Enter")],
                    [self.modifiers["Shift"], list("zxcvbnm"), "'", self.modifiers["Symbol"]],
                    [self.modifiers["Ctrl"], self.modifiers["Super"], self.modifiers["Alt"], "", ",", "."]]:
            box = Gtk.Box(css_name="row", hexpand=True)
            for i in row:
                if isinstance(i, list):
                    for it in i:
                        self.keys[it] = Key(it, it)
                        box.append(self.keys[it])
                elif isinstance(i, Gtk.Widget):
                    i.set_tooltip_text(i.get_name())
                    self.keys[i.get_name()] = i
                    box.append(self.keys[i.get_name()])
                else:
                    self.keys[i] = Key(i, i)
                    box.append(self.keys[i])
            self.rows.append(box)
        for i in box:
            if i.get_label() == "": i.add_css_class("space")
            else: i.set_hexpand(False)
        self.set_content(Gtk.WindowHandle(child=self.rows))
        motion = Gtk.EventControllerMotion(propagation_limit=Gtk.PropagationLimit.NONE, propagation_phase=Gtk.PropagationPhase.CAPTURE)
        self.add_controller(motion)
        motion.bind_property("contains-pointer", self, "has-hover", DEFAULT_BIND)
        self.sync()

    @classmethod
    def sync(cls):
        if Settings.virtual_keyboard:
            seat = WlProxy.get(WlInterface["seat"], gtk_get_pointer(Gdk.Display.get_default().get_default_seat(), "gdk_wayland_seat_get_wl_seat"))
            if not getattr(cls, "input_method", None):
                manager = Wayland.bind(cls.input_interface)
                if manager:
                    cls.input_method = manager.get_input_method(seat)
                    cls.input_method.dispatcher(cls.dispatcher)
                    manager.destroy()
            if not getattr(cls, "text_input", None):
                manager = Wayland.bind(cls.text_interface)
                if manager:
                    cls.text_input = manager.get_text_input(seat)
                    cls.text_input.enable()
                    cls.text_input.dispatcher(cls.dispatcher)
                    manager.destroy()
            if not getattr(cls, "virtual_keyboard", None):
                manager = Wayland.bind(cls.keyboard_interface)
                if manager:
                    cls.virtual_keyboard = manager.create_virtual_keyboard(seat)
                    seat.get_keyboard().dispatcher(cls.keyboard_dispatcher)
        else:
            for i in ("virtual_keyboard", "text_input", "input_method"):
                v = getattr(cls, i, None)
                if v:
                    v.destroy()
                    delattr(cls, i)

    @classmethod
    def get_codes(cls):
        if not getattr(cls, "codes", None):
            super().get_codes()
            cls.codes = dict((i.split("KEY_", 1)[-1], v) for i, v in cls.codes.items() if i.startswith("KEY_"))

    @staticmethod
    def close_button(b): b.get_root().close()

    @staticmethod
    def move(b):
        self = b.get_root()
        l = b.get_label()
        if l in ("←", "→"): self.move_x(-1 if l == "←" else 1)
        else: self.move_y(-1 if l == "↑" else 1)

    def idle_move(self, d, v=True):
        w = self.get_focus()
        Adw.Window.do_move_focus(self, d)
        if w == self.get_focus():
            s = [i for i in w.get_parent()]
            n = s.index(w)
            if d in (Gtk.DirectionType.UP, Gtk.DirectionType.DOWN):
                b = self.rows.get_last_child() if d == Gtk.DirectionType.UP else self.rows.get_first_child()
                c = [i for i in b]
                if n >= len(c) or len(c) > len(s) and w == s[-1]:
                    n = len(c) - 1
                self.set_focus(c[n])
            else: self.set_focus(s[0] if s[0] != w else s[-1])
        return v

    def move_focus(self, name, v):
        ex = getattr(self, f"{name}_move_focus", None)
        if ex: GLib.source_remove(ex)
        setattr(self, f"{name}_move_focus", None)
        d = getattr(Gtk.DirectionType, name.upper(), 0)
        if v:
            GLib.idle_add(self.idle_move, *(d, False))
            setattr(self, f"{name}_move_focus", GLib.timeout_add(150, self.idle_move, d))

    def toggle_context(self):
        if self.context.get_mapped(): self.context.popdown()
        else: self.show_popover_at_widget(self.context, self, 0, 0)

    def cancel(self, v):
        if v: return
        if self.context.get_mapped(): self.context.popdown()
        else: self.close()

    def confirm(self, v):
        if self.context.get_mapped():
            b = self.get_focus()
            if b and v: b.activate()
            return
        widget = self.get_focus()
        if isinstance(widget, MaskKey):
            if v: widget.set_active(not widget.get_active())
        elif isinstance(widget, Key):
            for i in self.keys.values():
                if i.get_active() and not isinstance(i, MaskKey) and not i == widget:
                    i.set_active(False)
                    self.send_key_widget(i, "released")
            self.send_key_widget(widget, "pressed" if v else "released")

    def get_av(self, h): return getattr(self.get_display().get_monitor_at_surface(self.get_surface()).get_geometry(), h) -  getattr(self.get_content(), f"get_{h}", )()

    def do_move_stuff(self, h, v):
        if not self.get_mapped(): return
        v = max(min(v, 1.0), -1.0)
        if v == 0: return
        setattr(self, h, max(getattr(self, h, 0) + (v * 6), 0))

    def move_x(self, amount): self.do_move_stuff("x", amount)
    def move_y(self, amount): self.do_move_stuff("y", amount)

    def do(self):
        if self.get_mapped(): self.close()
        else: self.present()

    @staticmethod
    def on_click(*args):
        self, e, n, x, y, signal, b, state = Window.click_to_args(*args)
        if self.context.get_mapped(): return self.context.popdown()
        w = self.pick(x, y, Gtk.PickFlags.DEFAULT)
        if b == 3:
            if signal == "pressed": self.show_popover_at_widget(self.context, self.get_content(), x, y)
            return
        key = w.get_ancestor(Key) if w else None
        if not key or isinstance(key, MaskKey): return
        if e: e.set_state(Gtk.EventSequenceState.CLAIMED)
        self.send_key_widget(key, signal)

    def send_key_widget(self, key, signal):
        k = key.get_name() or "Space"
        if self.modifiers["Symbol"].get_active() and k in Keyboard.masks_transform["Symbol"]:
            k = Keyboard.masks_transform["Symbol"][k]
        key.set_active(signal == "pressed")
        self.send(key=k, hold=signal == "pressed", release=signal == "released")

    @staticmethod
    def alias(k):
        for a, v in Keyboard.aliases.items():
            if k.lower() == a:
                k = v
        return k

    @staticmethod
    def send(key="", hold=True, release=True):
        if not key: return
        Keyboard.get_codes()
        ok = key
        if key in Keyboard.codes:
            n = ok
        else:
            n = Keyboard.alias(key).upper()
        m = n.replace("LEFT", "").replace("RIGHT", "").title()
        if m in Keyboard.modifiers:
            Keyboard.modifiers[m].set_active(hold)
            return
        key = Keyboard.codes.get(n, None)
        if key == None: return print("Keyboard:", ok, "not in codes")
        if not getattr(Keyboard, "virtual_keyboard", None): return
        for n in range(2):
            if n == 0 and hold or n == 1 and release:
                Keyboard.virtual_keyboard.key(0, key, int(hold if n == 0 else not release))
                Gdk.Display.get_default().flush()

    @staticmethod
    def keyboard_dispatcher(proxy, event, args):
        if event == "keymap":
            format, fd, size = args
            lseek(fd, 0, SEEK_SET)
            Keyboard.virtual_keyboard.keymap(format, fd, size)

    def present(self):
        if self.get_mapped(): return
        self.set_focus(None)
        self.set_focus(None)
        self.has_hover = True
        Pointer.send("BTN_LEFT")
        Adw.Window.present(self)
        if not hasattr(self, "_x"):
            self.realize()
            for i in ("x", "y"): Task.invoke(setattr, self, i, int(DataSetting[f"Keyboard Position {i.upper()}"] or 0))

    def close(self):
        for i in self.keys.values():
            if i.get_active():
                Task.invoke(i.set_active, False)
                if not isinstance(i, MaskKey): self.send_key_widget(i, "released")
        Task.invoke(self.set_visible, False)

    @staticmethod
    def dispatcher(proxy, event, args):
        if event == "enter" and Keyboard.showk.get_state().unpack(): Keyboard.present()
        if event == "leave" and Keyboard.hidek.get_state().unpack(): Keyboard.close()

Keyboard.masks_transform["Shift"]["'"] = '"'

class Notification(ListObject):
    app = GObject.Property(type=str)
    title = GObject.Property(type=str)
    description = GObject.Property(type=str)
    display = GObject.Property(type=object)

    def __init__(self, app="", title="", description="", display=None):
        if isinstance(display, tuple):
            display = list(display)
            for n, i in enumerate(display):
                if i == "themed":
                    display = {i: display[n + 1]}
                    break
                if i == "bytes":
                    display = {i: display[n + 1]}
                    break
        if isinstance(display, dict):
            if "themed" in display:
                display = Gio.ThemedIcon.new_from_names(display["themed"])
            elif "bytes" in display:
                display = Gio.BytesIcon.new(GLib.Bytes.new(display["bytes"]))
        if app and not display:
            if app + ".desktop" in DesktopApp.list.get_model():
                i = DesktopApp.list.get_model()[app + ".desktop"]
                if not i.display_icon: i.do_display_icon()
                display = i.display_icon
        super().__init__(app=app, title=title, description=description, display=display)
        self.__class__.list.prepend(self)
        if len(self.__class__.list) > 30: self.__class__.list.remove(31)
        if not (Notifications.get_mapped() or Notifications.do_not_disturb):
            for i in NotificationPopup.get_all(): Task.invoke(i.close)
            Task.invoke(NotificationPopup, self)

    @staticmethod
    def items_changed(*_):
        for i in NotificationPopup.get_all():
            if not i.get_content().get_child().item in Notification.list: i.close()

    def remove(self): self.__class__.list.remove(self)

    @staticmethod
    def remove_all(*_): Notification.list.replace()

Notification.list = List(Notification, list=True)

class NotificationItem(ListItem):
    parent_options = False
    def __init__(self, item=None):
        super().__init__(css_name="notification", css_classes=["card"], child=Gtk.Overlay(overflow=Gtk.Overflow.VISIBLE, child=Gtk.Box()))
        self.get_child().add_overlay(Button(tooltip_text="Remove", css_classes=("close", "circular"), icon_name="window-close", callback=self.__class__.remove, valign=Gtk.Align.START, halign=Gtk.Align.END))
        self.image = Gtk.Image(overflow=Gtk.Overflow.HIDDEN, pixel_size=92)
        self.image.bind_property("storage-type", self.image, "visible", DEFAULT_BIND, self.__class__.icon_bind)
        self.title = Gtk.Label(selectable=True, css_classes=("summary", "title-4"), halign=Gtk.Align.CENTER, hexpand=True, wrap=True, wrap_mode=Pango.WrapMode.WORD_CHAR, justify=Gtk.Justification.CENTER)
        self.body = Gtk.Label(selectable=True, css_classes=("body",), halign=Gtk.Align.CENTER, hexpand=True, wrap=True, wrap_mode=Pango.WrapMode.WORD_CHAR, justify=Gtk.Justification.CENTER)
        self.get_child().get_child().append(self.image)
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        box.append(self.title)
        box.append(self.body)
        for i in box: i.bind_property("label", i, "visible", DEFAULT_BIND, bool_bind)
        self.get_child().get_child().append(Gtk.ScrolledWindow(hexpand=True, child=box))
        self.item = item

    def bind(self):
        self.bindings.append(self.item.bind_property("app", self.image, "tooltip-text", DEFAULT_BIND))
        self.bindings.append(self.item.bind_property("title", self.title, "label", DEFAULT_BIND))
        self.bindings.append(self.item.bind_property("description", self.body, "label", DEFAULT_BIND))
        self.bindings.append(self.item.bind_property("display", self.image, "name", DEFAULT_BIND, self.__class__.do_icon_bind))

    @staticmethod
    def icon_bind(b, v): return v != Gtk.ImageType.EMPTY

    @staticmethod
    def do_icon_bind(b, v):
        image = b.get_property("target")
        if isinstance(v, Gio.File): image.set_from_file(v.get_path())
        if isinstance(v, Gdk.Paintable): image.set_from_paintable(v)
        if isinstance(v, Gio.Icon): image.set_from_gicon(v)
        if isinstance(v, str): image.set_from_icon_name(v)
        return ""

    @staticmethod
    def remove(b):
        self = b.get_ancestor(NotificationItem)
        for i in NotificationPopup.get_all(): i.close()
        if self and self.item: self.item.remove()

class NotificationPopup(Adw.ApplicationWindow):
    def __init__(self, notification):
        super().__init__(height_request=1, width_request=1, default_width=360, default_height=100, application=App.default, content=Gtk.WindowHandle(focusable=True, child=NotificationItem(notification)), title=f"{notification.app}'s notification" if notification.app else "Notification")
        self.add_css_class("notifications")
        self.add_css_class("shell-window")
        self.present()

    @staticmethod
    def get_all(): return [i for i in Gtk.Window.list_toplevels() if isinstance(i, NotificationPopup)]

class Notifications(Gtk.Overlay):
    do_not_disturb = GObject.Property(type=bool, default=False)
    pause = GObject.Property(type=bool, default=False)
    def __init__(self):
        global Notifications
        Notifications = self
        super().__init__()
        view = Gtk.ListView(model=Gtk.NoSelection(model=Notification.list), factory=NotificationItem.factory)
        view.set_css_classes([])
        self.set_child(Gtk.ScrolledWindow(child=view))
        self.do_not_disturb = DataSetting["Do Not Disturb"] or False
        self.connect("notify::do-not-disturb", self.__class__.dnd_changed)
        self.connect("notify::pause", self.__class__.pause_changed)
        empty = Adw.StatusPage(title="Empty", icon_name="preferences-system-notifications-symbolic")
        Notification.list.bind_property("n-items", empty, "visible", DEFAULT_BIND, invert_bool_bind)
        self.add_overlay(empty)
        self.add_css_class("notifications")
        NF_ID = "org.freedesktop.Notifications"
        NOTIFICATION_DBUS = {
            NF_ID: {
                "methods": { "GetCapabilities": { "capabilities": { "direction": "out", "type": "as" } }, "Notify": { "app_name": { "direction": "in", "type": "s" }, "replaces_id": { "direction": "in", "type": "u" }, "app_icon": { "direction": "in", "type": "s" }, "summary": { "direction": "in", "type": "s" }, "body": { "direction": "in", "type": "s" }, "actions": { "direction": "in", "type": "as" }, "hints": { "direction": "in", "type": "a{sv}" }, "expire_timeout": { "direction": "in", "type": "i" }, "id": { "direction": "out", "type": "u" },}, "CloseNotification": { "id": { "direction": "in", "type": "u" }, }, "GetServerInformation": { "name": { "direction": "out", "type": "s" }, "vendor": { "direction": "out", "type": "s" }, "version": { "direction": "out", "type": "s" }, "spec_version": { "direction": "out", "type": "s" },},  },
                "signals": { "NotificationClosed": { "id": "u", "reason": "u" }, "ActionInvoked": { "id": "u", "action_key": "s" }, "ActivationToken": { "id": "u", "activation_token": "s" } },
            },
        }
        self.dbus = DBUS(NOTIFICATION_DBUS, NF_ID, DBUS.path(NF_ID), self.__class__.handle_dbus, register=False)
        self.pause = DataSetting["Notifications Pause"] or False

    def setup_header(self, header):
        for i in (Button(callback=Notification.remove_all, tooltip_text="Clear All", icon_name="edit-clear-all", css_classes=("flat", "circular", "destructive-action",)),): header.pack_end(i)
        for i in (Button(t=Gtk.ToggleButton, tooltip_text="Do Not Disturb", icon_name="notifications-disabled", css_classes=("flat", "circular"), bindings=[(self, "do-not-disturb", None, "active", SYNC_BIND)]), Button(t=Gtk.ToggleButton, css_classes=("flat",), tooltip_text="Pause", icon_name="media-playback-pause", bindings=[(self, "pause", None, "active", SYNC_BIND)])): header.pack_start(i)

    @staticmethod
    def dnd_changed(self, p):
        DataSetting["Do Not Disturb"] = self.do_not_disturb

    @staticmethod
    def pause_changed(self, p):
        DataSetting["Notifications Pause"] = self.pause
        if self.pause: self.dbus.unregister()
        else: self.dbus.register()

    @staticmethod
    def handle_dbus(dbus=None, connection=None, sender=None, path=None, i="", m="", p=None, inv=None):
        if m == "CloseNotification": return inv.return_value(None) if inv else None
        if m == "GetServerInformation": return inv.return_value(GLib.Variant("(ssss)", ("Shell", "Shell", "1", "1.3"))) if inv else None
        if m == "GetCapabilities": return inv.return_value(GLib.Variant("(as)", (("actions", "body", "body-images", "body-markup", "icon-static", "persistence"),))) if inv else None
        if m == "Notify":
            app_name, replaces, app_icon, summary, body, actions, hints, expire = p
            v = hints.get("image-data", False) or hints.get("image-path", False) or app_icon
            p = None
            if isinstance(v, str):
                if v.startswith("file://"):
                    p = Gdk.Texture.new_for_filename(Path(ROOT, uri_decode(v)))
                else:
                    p = v
            elif isinstance(v, tuple) and len(v) == 7:
                p = Gdk.MemoryTexture.new(v[0], v[1], Gdk.MemoryFormat.R8G8B8A8 if v[3] else Gdk.MemoryFormat.R8G8B8,GLib.Bytes.new(v[6]), v[2])
            if not Notifications.pause: Notification(app=app_name, title=summary, description=body, display=p)
            return inv.return_value(GLib.Variant("(u)", (len(Notification.list),)))

class ClipboardData(ListObject):
    mimetypes = GObject.Property(type=object)
    paintable = GObject.Property(type=Gdk.Paintable)

    def __init__(self, mimetypes=None):
        super().__init__()
        self.mimetypes = mimetypes or {}
        self.__class__.list.prepend(self)
        if len(self.__class__.list) > 30: self.__class__.list.remove(31)

    def set(self):
        m = self.mimetypes
        self.mimetypes = None
        self.__class__.list.remove(self)
        Clipboard.set(m)

    def remove(self):
        self.mimetypes = None
        self.__class__.list.remove(self)
        if self.__class__.list[0]: self.__class__.list[0].set()

    @staticmethod
    def remove_all(*_):
        l = [i for i in ClipboardData.list]
        for i in [i for i in (Clipboard.masonry or [])]:
            if i.get_mapped():
                i.data.mimetypes = None
                if i.data in l: l.remove(i.data)
                Clipboard.masonry.remove(i)
        Task.invoke(ClipboardData.list.replace, l)

    def save(self):
        l = [Gio.content_type_get_description(Gio.content_type_from_mime_type(i.rsplit(";charset", 1)[0])) for i in self.mimetypes]
        d = Gtk.ScrolledWindow(vscrollbar_policy=Gtk.PolicyType.NEVER, child=Gtk.DropDown(model=Gtk.StringList.new(l)))
        p = Prompt(heading="Save", extra_child=d, callback=self.__class__.try_save, confirm_callback=False)
        p.data = self
        p.present(Clipboard.get_root())

    @staticmethod
    def try_save(d, r):
        data = getattr(d, "data", False)
        if not data: return
        del d.data
        l = list(data.mimetypes.keys())[d.get_extra_child().get_child().get_child().get_selected()]
        Gtk.FileDialog(initial_name="clipboard").save(Clipboard.get_root(), None, data.__class__.do_save, data.mimetypes[l])

    @staticmethod
    def do_save(a, b, d):
        try:
            f = a.save_finish(b)
            set_contents(f.get_path(), contents=d)
        except: return

    def get_search_term(self):
        if "text/uri-list" in self.mimetypes: return self.mimetypes["text/uri-list"].decode()
        if "image/png" in self.mimetypes: return "image"
        return self.mimetypes.get("text/plain;charset=utf-8", b"").decode()

    @staticmethod
    def items_changed(*_): Task.invoke(ClipboardData.do_items_change)

    def do_items_change():
        s = (Clipboard.search or "").lower()
        l = []
        for i in ClipboardData.list:
            if not s or s in i.get_search_term(): l.append(i)
        for i in [i for i in Clipboard.masonry]:
            if not i.data or not i.data in ClipboardData.list:
                i.data = None
                Clipboard.masonry.remove(i)
        if Clipboard.get_mapped():
            c = [i for i in Clipboard.masonry]
            Clipboard.masonry.remove_all()
            for i in l:
                existing = next((it for it in c if it.data == i), False)
                if existing: c.remove(existing)
                else:
                    existing = ClipboardItem(i)
                existing.set_visible(True)
                Clipboard.masonry.add(existing)
                existing.queue_resize()
                existing.queue_draw()
            for i in c:
                i.set_visible(False)
                Clipboard.masonry.add(i)
            Clipboard.do_status()
            Task.invoke(Clipboard.masonry.check_layout)

    def do_paintable(self):
        if self.paintable: return
        try:
            self.paintable = MediaStream(data=self.mimetypes["image/png"])
        except:
            self.paintable = Gtk.IconPaintable.new_for_file(Gtk.IconTheme.get_for_display(Gdk.Display.get_default()).lookup_icon("image-missing", None, -1, 1, Gtk.TextDirection.NONE, Gtk.IconLookupFlags.FORCE_SYMBOLIC).get_file(), 1, 1)
        Task.invoke(Clipboard.masonry.check_layout)

ClipboardData.list = List(ClipboardData, list=True)

class ClipboardItem(Gtk.Overlay):
    data = GObject.Property(type=ClipboardData)

    def __init__(self, data):
        super().__init__(css_name="clipboard", overflow=Gtk.Overflow.HIDDEN)
        classes = ["card"]
        self.data = data
        self.add_overlay(Button(callback=self.__class__.remove, halign=Gtk.Align.END, tooltip_text="Remove", valign=Gtk.Align.START, icon_name="window-close", css_classes=("circular", "close-button")))
        self.add_overlay(Button(callback=self.__class__.save, halign=Gtk.Align.START, tooltip_text="Save", valign=Gtk.Align.START, icon_name="document-save", css_classes=("circular", "save-button")))
        if "text/uri-list" in self.data.mimetypes:
            widget = Gtk.FlowBox(halign=Gtk.Align.CENTER, valign=Gtk.Align.START, selection_mode=Gtk.SelectionMode.NONE, max_children_per_line=200)
            widget.connect("child-activated", self.__class__.launch_file)
            for i in self.data.mimetypes["text/uri-list"].decode().split("\n"):
                if not i: continue
                image = Gtk.Image(halign=Gtk.Align.START, tooltip_text=i.strip())
                if i.startswith("file://"):
                    f = Gio.File.new_for_uri(i)
                    image.path = f.get_path()
                    if hasattr(Gtk.FileDialog, "set_icon"):
                        if hasattr(Gtk.FileDialog, "set_icon"): Gtk.FileDialog.set_icon(image, image.path)
                    else:
                        try:
                            info = Gio.File.new_for_path(image.path).query_info("standard::icon", Gio.FileQueryInfoFlags.NOFOLLOW_SYMLINKS)
                            image.set_from_gicon(info.get_icon())
                        except:
                            image.set_from_icon_name("image-missing-symbolic")
                elif i: image.set_from_gicon(Gio.content_type_get_icon(Gio.content_type_guess(i)[0]))
                else: image.set_from_icon_name("image-missing-symbolic")
                widget.append(image)
            classes.append("files")
            widget = Gtk.ScrolledWindow(child=widget)
            if not any(isinstance(i, Gtk.FileDialog) for i in Gtk.Window.list_toplevels()) and hasattr(Gtk.FileDialog, "data_uninit"): Task.invoke(Gtk.FileDialog.data_uninit)
        elif "image/png" in self.data.mimetypes:
            widget = Gtk.Picture(content_fit=Gtk.ContentFit.COVER)
            classes.append("image")
            self.data.bind_property("paintable", widget, "paintable", DEFAULT_BIND)
            if not self.data.paintable: Task(self.data.do_paintable).start()
        elif "text/plain;charset=utf-8" in self.data.mimetypes:
            t = self.data.mimetypes["text/plain;charset=utf-8"].decode()
            c = []
            if HAS_COLOR.search(t):
                for i in COLOR.findall(t):
                    co = RGBA(i, validate=True)
                    if not co.valid:
                        c = []
                        break
                    c.append(co)
            if c:
                c = [Gtk.ColorDialogButton(rgba=i, dialog=Gtk.ColorDialog(), vexpand=True, hexpand=True) for i in c]
                if len(c) > 1:
                    widget = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
                    classes.append("colors")
                    for i in c: widget.append(i)
                else:
                    widget = c[0]
                    classes.append("color")
            else:
                if is_online(t):
                    widget = Gtk.Label(use_markup=True, label=f"<a href=\"{GLib.markup_escape_text(t)}\">{GLib.markup_escape_text(t)}</a>")
                else:
                    widget = Gtk.Label(label=t)
        else:
            widget = Gtk.Label(label=" ".join(self.data.mimetypes.keys()))
        if isinstance(widget, Gtk.Label):
            widget.set_properties(hexpand=True, vexpand=True, justify=Gtk.Justification.CENTER, wrap=True, wrap_mode=Pango.WrapMode.WORD_CHAR)
            widget = Gtk.ScrolledWindow(child=widget)
            classes.append("text")
        self.set_css_classes(classes)
        self.set_child(widget)

    @staticmethod
    def launch_file(flowbox, child): AppChooser(uri=child.get_child().get_tooltip_text())

    @staticmethod
    def remove(b):
        self = b.get_ancestor(ClipboardItem)
        if self and self.data: self.data.remove()

    @staticmethod
    def save(b):
        self = b.get_ancestor(ClipboardItem)
        if self and self.data: self.data.save()

class Clipboard(Gtk.Overlay):
    list = []
    masonry = GObject.Property(type=Masonry)
    empty = GObject.Property(type=Adw.StatusPage)
    no_results = GObject.Property(type=Adw.StatusPage)

    search = GObject.Property(type=str)
    pause = GObject.Property(type=bool, default=False)

    drop_target_gtypes = (Gdk.RGBA, Gdk.Texture, Gdk.FileList, Gio.File, str)

    def __init__(self):
        global Clipboard
        Clipboard = self
        super().__init__()
        self.masonry = Masonry()
        self.set_child(self.masonry)
        self.empty, self.no_results = Adw.StatusPage(title="Empty", icon_name="edit-paste-symbolic", visible=True), Adw.StatusPage(title="No Results", icon_name="edit-find-symbolic", visible=False)
        self.add_overlay(self.empty)
        self.add_overlay(self.no_results)
        self.connect("notify::search", ClipboardData.items_changed)
        self.add_css_class("clipboard")
        self.connect("map", ClipboardData.items_changed)
        Window.controller_init(self)
        self.connect("notify::pause", self.__class__.pause_changed)
        App.default.set_accels_for_action("win.search", ["<primary>f"])

    def setup_header(self, header):
        search = Gtk.SearchEntry(placeholder_text="Search")
        self.bind_property("search", search, "text", SYNC_BIND)
        toolbar = header.get_ancestor(Adw.ToolbarView)
        search_bar = Gtk.SearchBar(child=search, key_capture_widget=self)
        if header.get_root() and not header.get_root().lookup_action("search"): header.get_root().add_action(Gio.SimpleAction.new_stateful("search", None, get_variant(False)))
        if header.get_root() and header.get_root().lookup_action("search"): header.get_root().lookup_action("search").bind_property("state", search_bar, "search-mode-enabled", SYNC_BIND, unpack_bind, variant_bind)
        toolbar.add_top_bar(search_bar)
        for i in (Button(callback=ClipboardData.remove_all, tooltip_text="Clear All", icon_name="edit-clear-all-symbolic", css_classes=("flat", "circular", "destructive-action",)),): header.pack_end(i)
        for i in (Button(t=Gtk.ToggleButton, icon_name="edit-find", tooltip_text="Search", bindings=((None, "active", search_bar, "search-mode-enabled", SYNC_BIND),)), Button(t=Gtk.ToggleButton, css_classes=("flat",), tooltip_text="Pause", icon_name="media-playback-pause", bindings=[(self, "pause", None, "active", SYNC_BIND)])): header.pack_start(i)

    def do_status(self):
        self.empty.set_visible(not self.search and len(ClipboardData.list) == 0)
        self.no_results.set_visible(self.search and not any(i.get_visible() for i in self.masonry.children))

    @staticmethod
    def pause_changed(self, p):
        DataSetting["Clipboard Pause"] = self.pause
        clipboard_backend = "ext_data_control_manager_v1" if "ext_data_control_manager_v1" in Wayland.interfaces else "zwlr_data_control_manager_v1" if "zwlr_data_control_manager_v1" in getattr(Wayland, "interfaces", {}) else False
        if self.pause:
            clipboard_backend = ""
        if clipboard_backend:
            prefix = clipboard_backend.split("_", 1)[0]
            version = Wayland.interfaces[clipboard_backend][1]
            if not getattr(self.__class__, "data_control_manager_interface", None):
                WlInterface(f"{prefix}_data_control_source_v1", version=version, requests=[("offer", "s"), ("destroy", "")], events=[("send", "sh"), ("cancelled", "")])
                WlInterface(f"{prefix}_data_control_offer_v1", version=version, requests=[("receive", "sh"), ("destroy", "")], events=[("offer", "s")])
                WlInterface(f"{prefix}_data_control_device_v1", version=version, requests=[("set_selection", "?o", WlInterface.types(f"{prefix}_data_control_source_v1")), ("destroy", ""), ("set_primary_selection", "?o", WlInterface.types(f"{prefix}_data_control_source_v1"))], events=[("data_offer", "n", WlInterface.types(f"{prefix}_data_control_offer_v1")), ("selection", "?o", WlInterface.types(f"{prefix}_data_control_offer_v1")), ("finished", ""), ("primary_selection", "?o", WlInterface.types(f"{prefix}_data_control_offer_v1"))])
                self.__class__.data_control_manager_interface = WlInterface(f"{prefix}_data_control_manager_v1", version=version, requests=[("create_data_source", "n", WlInterface.types(f"{prefix}_data_control_source_v1")), ("get_data_device", "no", WlInterface.types(f"{prefix}_data_control_device_v1", "seat")), ("destroy", "")])
            if not getattr(self, "data_control_manager", None):
                self.data_control_manager = Wayland.bind(self.__class__.data_control_manager_interface)
                if self.data_control_manager:
                    self.data_control_device = self.data_control_manager.get_data_device(WlProxy.get(WlInterface["seat"], gtk_get_pointer(Gdk.Display.get_default().get_default_seat(), "gdk_wayland_seat_get_wl_seat")))
                    self.data_control_device.dispatcher(self.__class__.data_control_device_dispatcher)
                    self.data_control_device.set_selection(None)
                    self.data_control_device.set_primary_selection(None)
        elif getattr(self, "data_control_manager", None):
            if getattr(self, "data_control_device", None):
                self.data_control_device.destroy()
                del self.data_control_device
            self.data_control_manager.destroy()
            del self.data_control_manager
        Gdk.Display.get_default().sync()

    @staticmethod
    def on_drop_target_drop(e, v, x, y):
        self = e.get_widget()
        w = self.pick(x, y, Gtk.PickFlags.DEFAULT)
        if isinstance(v, Gio.File):
            v = v.get_uri()
        if isinstance(v, Gdk.RGBA):
            if w and w.get_ancestor(Gtk.ColorDialogButton): w.get_ancestor(Gtk.ColorDialogButton).set_rgba(v)
            else: self.set(v.to_string())
        elif isinstance(v, Gdk.Texture): self.set({"image/png": v.save_to_png_bytes().get_data()})
        elif isinstance(v, Gdk.FileList): self.set({"text/uri-list": "\n".join(tuple(i.get_uri() for i in v)).encode()})
        else: self.set(v)
        return True

    @staticmethod
    def on_drag_source_prepare(e, x, y):
        self = e.get_widget()
        e.v, c, w = [], None, self.pick(x, y, Gtk.PickFlags.DEFAULT)
        ow = w
        o = w.get_ancestor(ClipboardItem) if w else None
        a = Gdk.DragAction.NONE
        if o and o.data:
            css = o.get_css_classes()
            if "colors" in css and ow.get_ancestor(Gtk.ColorDialogButton):
                css = ["color"]
                o = ow.get_ancestor(Gtk.ColorDialogButton)
            if "color" in css:
                color = o.get_rgba() if hasattr(o, "get_rgba") else o.get_child().get_rgba()
                a, c = Gdk.DragAction.COPY, Gdk.ContentProvider.new_union([Gdk.ContentProvider.new_for_bytes("text/plain;charset=utf-8", GLib.Bytes.new(color.to_string().encode())), Gdk.ContentProvider.new_for_value(color)])
            if "text" in css and "text/plain;charset=utf-8" in o.data.mimetypes:
                text = GLib.Bytes.new(o.data.mimetypes["text/plain;charset=utf-8"])
                e.v.append(o.data.mimetypes["text/plain;charset=utf-8"].decode())
                a, u = Gdk.DragAction.COPY, []
                for i in ("text/plain", "text/plain;charset=utf-8"): u.append(Gdk.ContentProvider.new_for_bytes(i, text))
                if o.get_child().get_child().get_child().get_use_markup(): u.append(Gdk.ContentProvider.new_for_bytes("text/uri-list", text))
                c = Gdk.ContentProvider.new_union(u)
            if "files" in css and "text/uri-list" in o.data.mimetypes:
                if ow.get_ancestor(Gtk.FlowBoxChild):
                    files = [ow.get_ancestor(Gtk.FlowBoxChild).get_child()]
                else:
                    files = [i.get_child() for i in o.get_child().get_child().get_child()]
                a, l = Gdk.DragAction.COPY | Gdk.DragAction.MOVE, Gdk.FileList.new_from_list([Gio.File.new_for_uri(i.get_tooltip_text()) for i in files])
                e.v.append(files)
                c = Gdk.ContentProvider.new_for_value(l)
            if "image" in css and "image/png" in o.data.mimetypes:
                a = Gdk.DragAction.COPY
                e.v.append(o.get_child().get_paintable())
                c = Gdk.ContentProvider.new_for_bytes("image/png", GLib.Bytes.new(o.data.mimetypes["image/png"]))
            e.set_state(Gtk.EventSequenceState.CLAIMED)
            Task.invoke(e.reset)
        else: e.reset()
        e.set_actions(a)
        e.set_content(c)
        return c

    @staticmethod
    def on_drag_source_drag_begin(e, d):
        self = e.get_widget()
        for i in e.v:
            if isinstance(i, list) and all(isinstance(it, Gtk.Image) for it in i):
                box = Gtk.FlowBox(halign=Gtk.Align.START, valign=Gtk.Align.START, selection_mode=Gtk.SelectionMode.NONE, max_children_per_line=200)
                for n, it in enumerate(i):
                    if n == 8 and not it == i[-1]:
                        box.append(Gtk.Label(opacity=0.4, css_classes=("title-2",), label=f"{len(i) - 8} +"))
                        break
                    image = Gtk.Image(pixel_size=92)
                    if it.get_paintable(): image.set_from_paintable(it.get_paintable())
                    elif it.get_gicon(): image.set_from_gicon(it.get_gicon())
                    box.append(image)
                return Gtk.DragIcon.get_for_drag(d).set_child(Adw.Clamp(maximum_size=300, child=box))
            if isinstance(i, Gdk.Paintable): return Gtk.DragIcon.get_for_drag(d).set_child(Adw.Clamp(tightening_threshold=300, maximum_size=300, orientation=Gtk.Orientation.VERTICAL, child=Adw.Clamp(css_name="media", margin_top=10, margin_start=10, tightening_threshold=300, maximum_size=300, child=Gtk.Picture.new_for_paintable(i))))
            if isinstance(i, str): Gtk.DragIcon.get_for_drag(d).set_child(Gtk.Label(margin_top=10, margin_start=10, label=i[:1000] + ("..." if len(i) > 1000 else ""), css_classes=["title-4"], ellipsize=Pango.EllipsizeMode.END))

    @staticmethod
    def on_drag_source_drag_end(e, d, de):
        e.set_content(None)
        e.set_actions(Gdk.DragAction.NONE)

    @staticmethod
    def on_click(e, *args):
        self = e.get_widget()
        bn = e.get_current_button()
        if isinstance(e, Gtk.GestureClick):
            n, x, y, signal = args
        else:
            x, y, signal = args
        w = self.pick(x, y, Gtk.PickFlags.DEFAULT)
        if not w: return
        if w.get_ancestor(Masonry):
            if isinstance(w, Gtk.Label) and w.get_use_markup():
                if not w.get_current_uri(): e.reset()
                return
            if signal != "released": return
            i = w.get_ancestor(ClipboardItem)
            if not (i and i.data): return
            b = w if isinstance(w, Gtk.Button) else w.get_ancestor(Gtk.ColorDialogButton) or w.get_ancestor(Gtk.Button)
            if b and b.get_tooltip_text() in ("Save", "Remove"): return
            if isinstance(b, Gtk.ColorDialogButton):
                if bn == 3:
                    i.data.remove()
                    Task.invoke(Clipboard.set, Palette.get_hex(b.get_rgba()) if Gdk.ModifierType.SHIFT_MASK in e.get_current_event_state() else b.get_rgba().to_string())
                    if Gdk.ModifierType.SHIFT_MASK in e.get_current_event_state(): Task.invoke(Toast, "Copied HEX", timeout=2)
            elif bn == 1:
                if signal != "released": return
                if i != w.get_ancestor(Masonry).children[0]: Task.invoke(i.data.set)

    @staticmethod
    def set(content):
        if isinstance(content, dict):
            mimetypes = content
        elif content:
            mimetypes = {"text/plain;charset=utf-8": content.encode()}
        else:
            mimetypes = {}
        if mimetypes and not any(mimetypes.values()):
            mimetypes = {}
        if mimetypes and not Clipboard.pause:
            e = next((i for i in ClipboardData.list if i.mimetypes and i.mimetypes == mimetypes), False)
            if e: return Task.invoke(e.set)
            e = ClipboardData.list[0]
            if "image/png" in mimetypes:
                if not b"END" in mimetypes["image/png"][-50:]:
                    if e and e.mimetypes and mimetypes["image/png"][:100] == e.mimetypes.get("image/png", b"")[:100]: return Task.invoke(e.set)
                    return
            ClipboardData(mimetypes)
        if getattr(Clipboard, "data_control_manager", False):
            if mimetypes:
                source = Clipboard.data_control_manager.create_data_source()
                source.mimetypes = mimetypes
                source.dispatcher(Clipboard.data_control_source_dispatcher)
                for i in mimetypes: source.offer(i)
                source.offer("x-wm-shell/clipboard")
            else:
                source = None
            Clipboard.data_control_device.set_selection(source)
            Gdk.Display.get_default().sync()
        else: Gdk.Display.get_default().get_clipboard().set_content(Gdk.ContentProvider.new_union([Gdk.ContentProvider.new_for_bytes(k, GLib.Bytes.new(v)) for k, v in mimetypes.items()]) if mimetypes else None)

    @staticmethod
    def do_read(offer):
        mimetypes = getattr(offer, "mimetypes", set())
        original = mimetypes.copy()
        if getattr(offer, "mimetypes", None): del offer.mimetypes
        if "image/png" in mimetypes:
            mimetypes = ["image/png"]
        for i in ("application/vnd.portal.filetransfer", "application/vnd.portal.files"):
            if i in mimetypes: mimetypes.remove(i)
        if "text/plain;charset=utf-8" in mimetypes:
            for i in [i for i in mimetypes if i.startswith("text/") and not i == "text/plain;charset=utf-8"]: mimetypes.remove(i)
            for i in ("UTF8_STRING", "STRING", "TEXT", "COMPOUND_TEXT", "SAVE_TARGETS"):
                if i in mimetypes: mimetypes.remove(i)
        data = {}
        r, w = pipe()
        for i in mimetypes:
            chunks = []
            set_blocking(r, True)
            offer.receive(i, w)
            if select([r], [], [], 3)[0]:
                set_blocking(r, False)
                while True:
                    try:
                        d = read(r, 1024)
                        if not d: break
                        chunks.append(d)
                    except: break
            else: continue
            data[i] = b"".join(chunks)
        for i in (r, w): close(i)
        if "application/vnd.portal.filetransfer" in original and "text/plain;charset=utf-8" in data and not "text/uri-list" in data:
            try:
                data["text/uri-list"] = list_to_str([uri_encode(i) for i in str_to_list(data["text/plain;charset=utf-8"].decode().replace("\x00", ""))]).encode()
            except Exception as e: print("Clipboard:", e)
        if offer in Clipboard.list:
            if offer != Clipboard.list[-1]: return
            if data and any(data.values()): Clipboard.set(data)
            Clipboard.list.remove(offer)

    @staticmethod
    def data_control_source_dispatcher(proxy, event, args):
        if event == "send":
            mime, fd = args
            try: write(fd, getattr(proxy, "mimetypes", {}).get(mime, b""))
            finally: close(fd)
        if event == "cancelled":
            if getattr(proxy, "mimetypes", None): del proxy.mimetypes
            Task.invoke(proxy.destroy)

    @staticmethod
    def data_control_device_dispatcher(proxy, event, args):
        if event == "data_offer": args[0].dispatcher(Clipboard.data_control_offer_dispatcher)
        if event == "selection":
            if getattr(args[0], "mimetypes", False):
                if "x-wm-shell/clipboard" in args[0].mimetypes:
                    del args[0].mimetypes
                    return
                Clipboard.list.append(args[0])
                GLib.timeout_add(max(0, (len(Clipboard.list) - 1) * 10), Task(Clipboard.do_read, args[0]).start)
        if event == "primary_selection" and args[0] and not Settings.primary_selection: Task.invoke(Clipboard.data_control_device.set_primary_selection, None)

    @staticmethod
    def data_control_offer_dispatcher(proxy, event, args):
        if event == "offer":
            if not hasattr(proxy, "mimetypes"):
                proxy.mimetypes = set()
            proxy.mimetypes.add(args[0])

class DesktopApp(ListObject):
    id = GObject.Property(nick="ID", type=str)
    icon = GObject.Property(type=str)
    name = GObject.Property(type=str)
    command = GObject.Property(type=str)
    custom = GObject.Property(type=int)
    mimetypes = GObject.Property(nick="MimeTypes", type=object)
    hidden = GObject.Property(type=bool, default=False)
    display_icon = GObject.Property(type=object)
    default = GObject.Property(type=object)

    table = "Apps"
    properties = ["custom", "id", "name", "hidden", "command", "icon", "mimetypes"]
    properties_extra = {"MimeTypes": "TEXT"}

    def __init__(self, path="", data=None, **kwargs):
        if not data:
            data = {}
        data = dict((k.lower(), v) for k, v in data.items())
        data.update(dict((k.lower(), v) for k, v in kwargs.items()))
        if isinstance(data.get("mimetypes", False), str):
            try:
                data["mimetypes"] = json(data["mimetypes"])
            except: pass
        if not isinstance(data.get("mimetypes", False), list):
            data["mimetypes"] = []
        default = {}
        if path:
            data["id"] = basename(path)
            keyfile = GLib.KeyFile()
            keyfile.load_from_file(path, GLib.KeyFileFlags.NONE)
            try:
                v = keyfile.get_value("Desktop Entry", "Icon")
            except:
                v = None
            default["icon"] = v
            try:
                v = keyfile.get_value("Desktop Entry", "Name")
            except:
                v = ""
            default["name"] = v or data["id"].rsplit(".desktop", 1)[0]
            try:
                v = keyfile.get_value("Desktop Entry", "Exec")
            except:
                v = ""
            default["command"] = v
            try:
                v = keyfile.get_value("Desktop Entry", "MimeType").strip(";").split(";")
            except:
                v = []
            default["mimetypes"] = v
            for k, v in default.items():
                data.setdefault(k, v)
                if not data[k]:
                    data[k] = v
        if not data.get("name", ""):
            data["name"] = f"Custom App {data['id']}"
        super().__init__(path=path, default=default, **data)

    @staticmethod
    def changed(self, p):
        if not self in DesktopApp.list.get_model(): return
        name = p.get_name().replace("-", "_")
        if not name in self.__class__.properties: return
        v = getattr(self, name, None)
        p = p.get_nick() or name.title().replace("_", " ")
        App.default.data.update(table="Apps", column=p, value=v, conditions="ID = ?", conds=(self.id, ))

    @staticmethod
    def items_changed(l, *_):
        if Settings.apps:
            App.default.data.table_clear("Apps")
            for i in l:
                v = i.to_dict()
                App.default.data.new(table="Apps", names=tuple(v.keys()), values=tuple(v.values()))

    @staticmethod
    def update(*_):
        apps = dict((i["ID"], i) for i in sorted(App.default.data.read(table="Apps", return_dict=True, force_tuple=True), key=DesktopApp.custom_sort))
        l = []
        d = set((HOST_SYSTEM_DATA if FLATPAK_ID else SYSTEM_DATA) + [HOST_DATA if FLATPAK_ID else DATA])
        d.add(Path(HOST_DATA if FLATPAK_ID else DATA, "flatpak/exports/share"))
        d.add(Path(ROOT, "var/lib/flatpak/exports/share"))
        d.add(Path(ROOT, "usr/share"))
        if not getattr(DesktopApp, "monitors", False):
            DesktopApp.monitors = []
            theme = Gtk.IconTheme.get_for_display(Gdk.Display.get_default())
            for i in d:
                monitor = Gio.File.new_for_path(Path(i, "applications")).monitor_directory(Gio.FileMonitorFlags.NONE)
                DesktopApp.monitors.append(monitor)
                monitor.connect("changed", DesktopApp.update)
                p = Path(i, "icons")
                theme.add_search_path(p)
                if "/flatpak/" in p:
                    try:
                        for r, dd, f in walk(Path(p, "hicolor")):
                            for it in dd: theme.add_search_path(Path(r, it))
                    except: pass
        for p in d:
            p = Path(p, "applications")
            if not exists(p): continue
            for i in list_dir(p):
                if not i.endswith(".desktop") or i.startswith(INFO["ID"]): continue
                l.append(DesktopApp(data=apps.get(i, {}), path=Path(p, i)))
        for k, v in apps.items():
            if not k.endswith(".desktop"): l.append(DesktopApp(id=k, data=v))
        a = dict((i, n) for n, i in enumerate(apps))
        for i in l:
            i.custom = a.get(i.id, 0)
        DesktopApp.list.get_model().replace(l)

    @staticmethod
    def custom_sort(self): return self.get("Custom", 0) if isinstance(self, dict) else getattr(self, "custom", 0)

    def launch(self, uris=None):
        uris = uris or []
        if Apps.get_mapped(): Apps.set_visible(False)
        command = GLib.shell_parse_argv(self.command)
        if not command[0]: return
        command = command[1]
        for n, i in enumerate(command):
            if uris:
                if "%U" in i:
                    command[n] = i.replace("%U", " ".join(uris))
                elif "%F" in command:
                    command[n] = i.replace("%F", " ".join([GLib.shell_quote(uri_decode(i)) for i in uris]))
                elif "%u" in i:
                    command[n] = i.replace("%u", uris[0])
                elif "%f" in i:
                    command[n] = i.replace("%f", uri_decode(uris[0]))
            else:
                for it in ("F", "U"):
                    for ite in (it, it.lower()):
                        for item in ("", "\"", "'"):
                            command[n] = command[n].replace(f"{item}%{ite}{item}", "").strip()
        command = [i for i in command if i]
        if command:
            if getattr(Niri, "connection", None): Niri.request("Action", { "Spawn": { "command": command } })
            else: Spawner(command, detach=True)

    def do_display_icon(self):
        v = self.icon or "image-x-generic-symbolic"
        if "/" in v:
            if "://" in v:
                v = uri_decode(v)
            if v.endswith(".svg"): setattr(self, "display_icon", Gtk.IconPaintable.new_for_file(Gio.File.new_for_path(Path(ROOT, v)), 1, 1))
            else: setattr(self, "display_icon", Gio.File.new_for_path(v))
        else: setattr(self, "display_icon", v)

    def do_icon(self, i):
        if not self.display_icon: self.do_display_icon()
        if isinstance(self.display_icon, Gdk.Paintable): i.set_from_paintable(self.display_icon)
        elif isinstance(self.display_icon, Gio.File): i.set_from_file(self.display_icon.get_path())
        elif isinstance(self.display_icon, str): i.set_from_icon_name(self.display_icon)

DesktopApp.list = Gtk.SortListModel(model=List(DesktopApp, unique="id", static=True, list=True))

class LastUsed(ListObject):
    mimetype = GObject.Property(nick="MimeType", type=str)
    app = GObject.Property(type=str)
    table = "Last Used"
    properties = ["mimetype", "app"]

    @staticmethod
    def changed(self, p):
        name = p.get_name().replace("-", "_")
        if not name in self.__class__.properties: return
        v = getattr(self, name, None)
        p = p.get_nick() or name.title().replace("_", " ")
        App.default.data.update(table="Last Used", column=p, value=v, conditions="MimeType = ?", conds=(self.mimetype, ))

    @staticmethod
    def items_changed(l, *_):
        if not hasattr(LastUsed, "list"): return
        App.default.data.table_clear("Last Used")
        for i in LastUsed.list:
            v = i.to_dict()
            App.default.data.new(table="Last Used", names=tuple(v.keys()), values=tuple(v.values()))

LastUsed.list = List(LastUsed, unique="mimetype", list=True, static=True)

class AppChooser(Window):
    uri = GObject.Property(type=str)
    handle = GObject.Property(type=str)
    content_type = GObject.Property(type=str)
    activation_token = GObject.Property(type=str)
    filter = GObject.Property(type=Gtk.Filter)
    @staticmethod
    def all_filter_expression(a, b): return bool(b)
    all_filter = Gtk.BoolFilter(expression=Gtk.ClosureExpression.new(bool, all_filter_expression, [Gtk.PropertyExpression.new(DesktopApp, None, "mimetypes")]))
    default_filters = GObject.Property(type=Gtk.EveryFilter)

    def __init__(self, inv=None, handle="", app_id="", parent_window="", choices="", options=None, content_type="", uri="", function=None):
        super().__init__()
        self.handle = handle
        if self.handle: Request.export(self.handle, self.close)
        self.function = function
        options = options or {}
        self.add_action(Gio.SimpleAction.new_stateful("show-all", None, get_variant(False)))
        self.activation_token = options.get("activation_token", "")
        if inv: inv.return_value(GLib.Variant("(ua{sv})", (1, {})))
        self.uri = options.get("uri", "") or uri
        self.content_type = options.get("content_type", False) or content_type or ""
        if not self.content_type and self.uri.startswith("file://"):
            f = Gio.File.new_for_uri(self.uri)
            if exists(f):
                self.content_type = f.query_info("standard::content-type", Gio.FileQueryInfoFlags.NOFOLLOW_SYMLINKS).get_content_type()
        if not self.content_type:
            if is_online(self.uri):
                self.content_type = "x-scheme-handler/" + self.uri.split("://", 1)[0]
            else:
                self.content_type = Gio.content_type_guess(self.uri)[0]
        sorter = Gtk.CustomSorter()
        sorter.set_sort_func(self.__class__.do_sort, getattr(LastUsed.list[self.content_type], "app", ""))
        filter = Gtk.FilterListModel(model=Gtk.SortListModel(model=DesktopApp.list, sorter=sorter))
        self.bind_property("filter", filter, "filter", DEFAULT_BIND)
        self.default_filters = Gtk.EveryFilter()
        self.default_filters.append(self.__class__.all_filter)
        self.default_filters.append(Apps.hidden_filter)
        self.default_filters.append(Gtk.BoolFilter(expression=Gtk.ClosureExpression.new(bool, self.__class__.do_filter, [Gtk.PropertyExpression.new(self.__class__, Gtk.ObjectExpression.new(self), "content-type")])))
        self.lookup_action("show-all").bind_property("state", self, "filter", DEFAULT_BIND, self.__class__.filter_bind)
        gridview = Gtk.GridView(single_click_activate=True, factory=DesktopAppItem.factory, min_columns=3, model=Gtk.NoSelection(model=filter))
        gridview.set_css_classes([])
        gridview.connect("activate", self.__class__.selection_activate)
        App.default.set_accels_for_action("win.show-all", ["<primary>h"])
        overlay = Gtk.Overlay(child=Gtk.ScrolledWindow(child=gridview))
        status = Adw.StatusPage(title="No Apps", icon_name="preferences-desktop-apps-symbolic")
        gridview.get_model().bind_property("n-items", status, "visible", DEFAULT_BIND, invert_bool_bind)
        overlay.add_overlay(status)
        self.set_content(Adw.ToolbarView(content=overlay))
        header = Adw.HeaderBar()
        header.pack_end(Button(action_name="win.show-all", bindings=[(self.lookup_action("show-all"), "state", None, "tooltip-text", None, self.__class__.tooltip_bind), (None, "tooltip-text", None, "icon-name", None, self.__class__.icon_bind)]))
        header.set_tooltip_text(self.uri)
        self.get_content().add_top_bar(header)
        self.set_properties(title=options.get("filename", "") or (basename(uri_decode(self.uri)) if self.uri.startswith("file://") else self.uri ), default_width=360, default_height=400)
        self.present()
        self.connect("close-request", self.__class__.do_close)

    @staticmethod
    def close_email(self, p):
        self.i.return_value(GLib.Variant("(ua{sv})", (not bool(p), {})))
        self.i = None

    @staticmethod
    def do_close(self):
        if self.function: self.function(self, False)
        if self.handle: Request.remove(self.handle)
        self.function = None
        self.handle = None

    @staticmethod
    def tooltip_bind(b, v): return "Show Default" if v.unpack() else "Show All"

    @staticmethod
    def icon_bind(b, v): return "view-reveal-symbolic" if v == "Show All" else "view-conceal-symbolic"

    @staticmethod
    def do_filter(a, b): return b in a.mimetypes or any(i.endswith("/*") and b.startswith(i.rstrip("/*")) for i in a.mimetypes)

    @staticmethod
    def filter_bind(b, v): return AppChooser.all_filter if v.unpack() else b.get_property("target").default_filters

    @staticmethod
    def do_sort(a, b, last):
        a_last = a.id == last
        if a_last != b.id: return -1 if a_last else 1
        return 0

    @staticmethod
    def on_key_pressed(e, v, c, s):
        if v == Gdk.KEY_Escape:
            e.get_widget().get_root().close()
            return True

    @staticmethod
    def selection_activate(g, p):
        self = g.get_root()
        if not self: return
        i = g.get_model().get_item(p)
        i.launch([self.uri])
        if not LastUsed.list[self.content_type]: LastUsed.list.add(mimetype=self.content_type)
        LastUsed.list[self.content_type].app = i.id
        self.__class__.do_close(self)
        self.close()

class DesktopAppItem(ListItem):
    parent_options = False
    def __init__(self): super().__init__(css_name="desktop-app-item", child=Gtk.Image())

    def bind(self):
        self.bindings.append(self.item.bind_property("name", self, "tooltip-text", DEFAULT_BIND))
        self.bindings.append(self.item.bind_property("display-icon", self.get_child(), "name", DEFAULT_BIND, self.__class__.icon_bind))

    @staticmethod
    def icon_bind(b, v):
        b.get_property("source").do_icon(b.get_property("target"))
        return ""

class AppEditor(Window):
    app = GObject.Property(type=DesktopApp)
    box = GObject.Property(type=Adw.PreferencesGroup)
    def __init__(self, app):
        box = Adw.PreferencesGroup()
        super().__init__(content=Adw.ToolbarView(content=Gtk.ScrolledWindow(child=box)))
        self.box = box
        self.app = app
        self.set_properties(default_width=450, default_height=450, title=app.id)
        header = Adw.HeaderBar(show_end_title_buttons=False, show_start_title_buttons=False)
        header.pack_start(Button(callback=self.__class__.cancel, label="Cancel"))
        header.pack_end(Button(callback=self.__class__.confirm, label="Confirm", css_classes=("suggested-action",)))
        self.get_content().add_top_bar(header)
        box.add(Adw.EntryRow(title="Name", text=app.name))
        box.add(Adw.EntryRow(title="Icon", text=app.icon))
        box.add(Adw.EntryRow(title="Command", text=app.command))
        box.add(TagRow(title="MimeType", tags=app.mimetypes or []))
        self.present()

    @staticmethod
    def cancel(b): b.get_root().close()

    @staticmethod
    def confirm(b):
        self = b.get_root()
        v = {}
        r = []
        row = self.box.get_row(0)
        while row:
            r.append(row)
            row = self.box.get_row(len(r))
        for i in r:
            k = ("MimeTypes" if i.get_title() == "MimeType" else i.get_title()).lower()
            v = i.get_text() if isinstance(i, Adw.EntryRow) else i.tags
            if not v and k in self.app.default: setattr(self.app, k, self.app.default[k])
            else: setattr(self.app, k, v)
        self.app.display_icon = None
        self.app = None
        self.close()

class Apps(LayerShell):
    wm_connect = False
    drop_target_gtypes = (DesktopApp,)

    search = GObject.Property(type=Gtk.SearchEntry)
    context = GObject.Property(type=Gtk.Popover)
    context_widget = GObject.Property(type=Gtk.Widget)
    default_menu = GObject.Property(type=Gio.Menu)
    filters = GObject.Property(type=Gtk.EveryFilter)

    alphabetical_sort = Gtk.StringSorter(expression=Gtk.PropertyExpression.new(DesktopApp, None, "name"))
    custom_sort = Gtk.NumericSorter(expression=Gtk.PropertyExpression.new(DesktopApp, None, "custom"))
    hidden_filter = Gtk.BoolFilter(invert=True, expression=Gtk.PropertyExpression.new(DesktopApp, None, "hidden"))

    def __init__(self):
        global Apps
        Apps = self
        super().__init__(layer=("OVERLAY" if getattr(Wayfire, "connection", None) else "TOP"), target=True, keyboard_mode="EXCLUSIVE", css_name=self.__class__.__name__.lower())
        self.context = Gtk.PopoverMenu(has_arrow=False)
        self.search = Gtk.SearchEntry(opacity=0, can_target=False)
        self.search.set_key_capture_widget(self)
        self.set_content(Gtk.Overlay(hexpand=True, vexpand=True, child=self.search))
        self.filters = Gtk.EveryFilter()
        self.filters.append(Gtk.StringFilter.new(Gtk.PropertyExpression.new(DesktopApp, None, "name")))
        self.search.bind_property("text", self.filters[-1], "search", DEFAULT_BIND)
        filter = Gtk.FilterListModel(filter=self.filters, model=DesktopApp.list)
        gridview = Gtk.GridView(single_click_activate=True, factory=DesktopAppItem.factory, min_columns=6, model=Gtk.NoSelection(model=filter))
        gridview.set_css_classes([])
        gridview.connect("activate", self.__class__.selection_activate)
        self.get_content().add_overlay(Gtk.ScrolledWindow(child=gridview, hscrollbar_policy=Gtk.PolicyType.NEVER))
        self.get_content().get_last_child().get_vscrollbar().set_visible(False)
        self.get_content().add_overlay(Gtk.Box(orientation=Gtk.Orientation.VERTICAL, visible=False, valign=Gtk.Align.CENTER, vexpand=True))
        for i in (Gtk.Image(icon_name="edit-find-symbolic", pixel_size=256), Gtk.Label(label="No Results")): self.get_content().get_last_child().append(i)
        gridview.get_model().bind_property("n-items", self.get_content().get_last_child(), "visible", DEFAULT_BIND, invert_bool_bind)
        App.default.data.persist_action(self, "Show Hidden", ("Apps Show Hidden", False), "Settings", "Value", "Key = ?", ("Apps Show Hidden",)).connect("notify::state", self.__class__.do_hidden)
        self.__class__.do_hidden()
        App.default.data.persist_action(self, "Sort", ("Apps Sort", "Alphabetical"), "Settings", "Value", "Key = ?", ("Apps Sort",)).bind_property("state", DesktopApp.list, "sorter", DEFAULT_BIND, self.__class__.sort_bind)
        self.default_menu = Gio.Menu.new()
        self.default_menu.append_section(None, Menu(dict((f"Sort by {i}", f"win.sort::{i}") for i in ("Alphabetical", "Custom"))))
        self.default_menu.append_section(None, Menu({"Show Hidden": "win.show-hidden", "Reload": "win.action::Reload", "Add New": "win.action::Add New"}))
        self.add_action(Gio.SimpleAction.new("action", get_variant("str").get_type()))
        self.lookup_action("action").connect("activate", self.__class__.act)
        App.default.set_accels_for_action("win.show-hidden", ["<primary>h"])
        self.sync()

    @classmethod
    def sync(cls):
        if cls.wm_connect: WM.disconnect(cls.wm_connect)
        if Settings.apps:
            cls.wm_connect = WM.connect("notify::is-overview", cls.overview_changed)
            LastUsed.list = List(LastUsed, unique="mimetype", static=True, list=App.default.data.read(table=LastUsed.table, return_dict=True, force_tuple=True))
            DesktopApp.update()
        else:
            cls.wm_connect = False
            LastUsed.list.replace([])
            for i in getattr(DesktopApp, "monitors", []): i.cancel()
            DesktopApp.monitors = []
            DesktopApp.list.get_model().replace([])

    @staticmethod
    def sort_bind(b, v):
        if "Custom" in v.unpack(): return Apps.custom_sort
        return Apps.alphabetical_sort

    @staticmethod
    def do_hidden(*_):
        while Apps.filters.get_n_items() > 1: Apps.filters.remove(1)
        if not Apps.lookup_action("show-hidden").get_state().unpack(): Apps.filters.append(Apps.hidden_filter)

    @staticmethod
    def selection_activate(g, p): g.get_model().get_item(p).launch()

    @staticmethod
    def overview_changed(*_):
        if Apps.get_mapped() and WM.is_overview: Task.invoke(Apps.set_visible, False)

    @staticmethod
    def act(a, b):
        b = b.unpack().strip("'")
        i = Apps.context_widget
        if b == "Reload": DesktopApp.update()
        if b == "Open": i.item.launch()
        if b.lower().endswith("hide"):
            i.item.hidden = b == "Hide"
        if b == "Edit":
            AppEditor(i.item)
            Apps.set_visible(False)
        if b == "Remove": DesktopApp.list.get_model().remove(i.item)
        if b == "Add New":
            l = []
            for i in DesktopApp.list.get_model():
                if i.id and i.id.isdigit(): l.append(int(i.id))
            n = 1
            while n in l:
                n += 1
            DesktopApp.list.get_model().append(DesktopApp(id=str(n), custom=max((i.custom for i in DesktopApp.list.get_model()), default=0)))

    @staticmethod
    def do(*_):
        if Apps.get_mapped(): Apps.set_visible(False)
        else:
            if WM.is_overview: Niri.request("Action", {"ToggleOverview": {}})
            Apps.present()
            Apps.search.grab_focus()

    @staticmethod
    def on_click(e, *args):
        if isinstance(e, Gtk.GestureClick):
            n, x, y, signal = args
            if signal != "released": return
        else:
            x, y, signal = args
        self = e.get_widget().get_root()
        if self.context.get_mapped(): return self.context.popdown()
        self.context_widget = self.pick(x, y, Gtk.PickFlags.DEFAULT)
        if e.get_current_button() != 3:
            self.context_widget = None
            return
        if self.context_widget.get_ancestor(DesktopAppItem):
            self.context_widget = self.context_widget.get_ancestor(DesktopAppItem)
            actions = ["Open", ["Edit", "Unhide" if self.context_widget.item.hidden else "Hide"], "Remove" if not self.context_widget.item.id.endswith(".desktop") else ""]
            menu = Gio.Menu.new()
            for i in actions:
                if isinstance(i, list) and all(it for it in i):
                    m = Gio.Menu.new()
                    for it in i: m.append(it, f"win.action::{it}")
                    menu.append_section(None, m)
                    m.freeze()
                elif not isinstance(i, list) and i:
                    m = Gio.Menu.new()
                    m.append(i, f"win.action::{i}")
                    menu.append_section(None, m)
                    m.freeze()
            self.context.set_menu_model(menu)
        else:
            self.context_widget = None
            self.context.set_menu_model(self.default_menu)
        self.show_popover_at_widget(self.context, self.get_content(), x, y)

    @staticmethod
    def on_key_pressed(e, v, c, s):
        self = e.get_widget().get_root()
        if v == Gdk.KEY_Escape:
            if self.search.get_text() == "": self.set_visible(False)
            else: self.search.set_text("")

    @staticmethod
    def on_drag_source_prepare(e, x, y):
        self = e.get_widget().get_root()
        w = self.pick(x, y, Gtk.PickFlags.DEFAULT)
        self.context_widget = w.get_ancestor(DesktopAppItem) if w and w.get_ancestor(DesktopAppItem) and self.lookup_action("sort").get_state().unpack() == "Custom" else None
        c = None
        if self.context_widget:
            e.set_actions(Gdk.DragAction.MOVE)
            c = Gdk.ContentProvider.new_for_value(self.context_widget.item)
        else: e.set_actions(Gdk.DragAction.NONE)
        e.set_content(c)
        return c

    @staticmethod
    def on_drag_source_drag_begin(e, d):
        self = e.get_widget().get_root()
        if self.context_widget: Gtk.DragIcon.get_for_drag(d).set_child(Gtk.Picture(paintable=Gtk.WidgetPaintable.new(self.context_widget)))

    @staticmethod
    def on_drag_source_drag_end(e, d, de):
        e.set_content(None)
        e.set_actions(Gdk.DragAction.NONE)
        e.get_widget().get_root().context_widget = None

    @staticmethod
    def on_drop_target_drop(e, v, x, y):
        self = e.get_widget().get_root()
        if not self.context_widget: return
        self.clear_drop()
        h = self.pick(x, y, Gtk.PickFlags.DEFAULT)
        h = h.get_ancestor(DesktopAppItem) if h else None
        if h and h.item != self.context_widget.item:
            l = [DesktopApp.list.get_item(i) for i in range(DesktopApp.list.get_n_items())]
            start = l.index(h.item)
            l.remove(self.context_widget.item)
            l.insert(start, self.context_widget.item)
            for n, i in enumerate(l):
                i.custom = n
            self.__class__.custom_sort.set_expression(Gtk.PropertyExpression.new(DesktopApp, None, "custom"))
            return True

    @staticmethod
    def on_drop_target_motion(e, x, y):
        self = e.get_widget().get_root()
        if not self.context_widget: return Gdk.DragAction.NONE
        self.clear_drop()
        w = self.pick(x, y, Gtk.PickFlags.DEFAULT)
        self.highlight = w.get_ancestor(DesktopAppItem) if w else None
        if self.highlight and self.highlight.item == self.context_widget.item:
            self.highlight = None
        if self.highlight: self.highlight.add_css_class("highlight")
        return Gdk.DragAction.MOVE

    def clear_drop(self):
        if getattr(self, "highlight", False): self.highlight.remove_css_class("highlight")
        self.highlight = None

class PortalFileDialog(Gtk.FileDialog):
    invocation = GObject.Property(type=Gio.DBusMethodInvocation)
    handle = GObject.Property(type=str)
    files = GObject.Property(type=object)
    opt = GObject.Property(type=object)
    cancellable = GObject.Property(type=Gio.Cancellable)
    def __init__(self, invocation, operation, handle, app_id, parent_window, title, options):
        v = options.get("current_folder", None)
        if v:
            v = Gio.File.new_for_path(bytes(v).rstrip(b"\x00").decode())
        filters = options.get("filters", None) or None
        default_filter = options.get("current_filter", None)
        if default_filter:
            if default_filter[1][0][0] == 1 and default_filter[1][0][1] == "*/*":
                default_filter = None
            else:
                if not filters:
                    filters = [("All Files", [(0, "*")]), default_filter]
                default_filter = self.__class__.convert_filter(default_filter)
        if filters:
            filters = list(filters)
            if not any(i[0] == "All Files" and i[1][0] == 0 for i in filters): filters.insert(0, ("All Files", [(0, "*")]))
            l = Gio.ListStore.new(Gtk.FileFilter)
            for i in filters: l.append(self.__class__.convert_filter(i))
            filters = l
        super().__init__(cancellable=Gio.Cancellable.new(), title=title, modal=options.get("modal", True), accept_label=options["accept_label"].replace("_", "") if options.get("accept_label", False) else " File".join(operation.split("File")), initial_name=options.get("current_name", ""), initial_folder=v, default_filter=default_filter, filters=filters)
        self.handle = handle
        def f(): self.cancellable.cancel()
        Request.export(self.handle, f)
        self.multiple = options.get("multiple", False)
        self.opt = options
        if getattr(self, "extra_menu", None) and options.get("choices", False):
            self.extra_menu = m = Menu()
            c = []
            for i in options.get("choices", []):
                c.append(i[0])
                v = bool(i[-1]) if not i[2] else i[-1]
                variant = get_variant(v)
                self.add_action(Gio.SimpleAction.new_stateful(i[0], variant.get_type() if type(v) == str else None, variant))
                if type(v) == str: m.append_submenu(i[1], Menu(dict((it[1], f"win.{i[0]}::{it[0]}") for it in i[2])))
                else: m.append(i[1], f"win.{i[0]}")
        self.invocation = invocation
        self.files = [bytes(i).rstrip(b"\x00").decode() for i in options.get("files", [])]
        if operation == "OpenFile":
            if options.get("directory", False):
                if self.multiple: self.select_multiple_folders(cancellable=self.cancellable, callback=self.__class__.do, user_data=operation)
                else: self.select_folder(cancellable=self.cancellable, callback=self.__class__.do, user_data=operation)
            else:
                if self.multiple: self.open_multiple(cancellable=self.cancellable, callback=self.__class__.do, user_data=operation)
                else: self.open(cancellable=self.cancellable, callback=self.__class__.do, user_data=operation)
        if operation == "SaveFile": self.save(cancellable=self.cancellable, callback=self.__class__.do, user_data=operation)
        if operation == "SaveFiles": self.select_folder(cancellable=self.cancellable, callback=self.__class__.do, user_data=operation)

    @staticmethod
    def convert_filter(filter):
        f = Gtk.FileFilter(name=filter[0])
        for i in filter[1]:
            if i[0] == 0: f.add_pattern(i[1])
            elif i[0] == 1: f.add_mime_type(i[1])
        return f

    @staticmethod
    def do(self, r, operation):
        try:
            if not self.invocation: return self.end()
            f = None
            if operation == "OpenFile":
                if self.opt.get("directory", False):
                    if self.multiple:
                        f = self.select_multiple_folders_finish(r)
                    else:
                        f = self.select_folder_finish(r)
                else:
                    if self.multiple:
                        f = self.open_multiple_finish(r)
                    else:
                        f = self.open_finish(r)
            if operation == "SaveFile":
                f = self.save_finish(r)
            if operation == "SaveFiles":
                f = self.select_folder_finish(r)
                if self.files:
                    selected = []
                    for i in self.files:
                        ff, n = f.get_child(i), 0
                        while ff.query_exists() or any(it for it in selected if it == ff.get_uri()):
                            n += 1
                            ff = f.get_child(f"{i} ({n})")
                        selected.append(ff)
                    f = selected
                else:
                    f = []
            if f == None: return self.end()
            if isinstance(f, Gio.File):
                f = [f.get_uri()]
            else:
                f = [i.get_uri() for i in f]
            if FLATPAK_ID:
                for n, i in enumerate(f):
                    f[n] = f[n].replace(f"file://{ROOT}", "file:///")
            v = {"uris": GLib.Variant("as", f)}
            if operation == "OpenFile":
                v["writable"] = GLib.Variant("b", False)
            f = self.get_property("default-filter")
            if operation in ("OpenFile", "SaveFile") and f:
                f = next((i for i in self.opt.get("filters", []) if i[0] == f.get_name()), None)
                if f:
                    v["current_filter"] = GLib.Variant("(sa(us))", f)
            if getattr(self, "extra_menu"):
                c = []
                for i in self.opt.get("choices", []):
                    va = self.lookup_action(i).get_state().unpack()
                    c.append((i, str(va).lower() if isinstance(va, bool) else va))
                v["choices"] = GLib.Variant("a(ss)", c)
            self.invocation.return_value(GLib.Variant("(ua{sv})", (0, v)))
            self.invocation = None
        except Exception as e:
            if str(e).strip(): print("PortalFileDialog:", e)
        self.end()

    def end(self):
        if self.invocation: self.invocation.return_value(GLib.Variant("(ua{sv})", (1, {})))
        if self.handle: Request.remove(self.handle)
        if not any(i != self and isinstance(i, Gtk.FileDialog) for i in Gtk.Window.list_toplevels()) and getattr(Gtk.FileDialog, "data_uninit", None): Gtk.FileDialog.data_uninit()

class Niri:
    seen_sessions = []
    def __init__(self):
        super().__init__()
        self = self.__class__
        s = GLib.getenv("NIRI_SOCKET")
        if FLATPAK_ID:
            s = Path(ROOT, s)
        address = Gio.UnixSocketAddress.new(s)
        try:
            connection = Gio.SocketClient().connect(address)
        except:
            print("Could not connect to Niri")
            return
        connection.get_output_stream().write_all("\"EventStream\"\n".encode())
        connection.get_output_stream().close()
        reader = Gio.DataInputStream.new(connection.get_input_stream())
        reader.read_line_async(GLib.PRIORITY_DEFAULT, None, self.read_line_async)
        self.connection = Gio.SocketClient().connect(address)
        self.reader = Gio.DataInputStream.new(self.connection.get_input_stream())

    @staticmethod
    def request(r, args={}):
        Niri.connection.get_output_stream().write_all(((json_string({r: args}) if r == "Action" else f'"{r}"') + "\n").encode(), None)
        Niri.connection.get_output_stream().flush()
        return Niri.reader.read_line_utf8()[0]

    @staticmethod
    def read_line_async(reader, r):
        line, size = reader.read_line_finish_utf8(r)
        if not line: return reader.read_line_async(GLib.PRIORITY_DEFAULT, None, Niri.read_line_async)
        if line.startswith("{\"OverviewOpenedOrClosed"):
            WM.is_overview = "true" in line
        elif line.startswith(("{\"CastsChanged", "{\"CastStartedOrChanged")):
            casts = json(line)["CastsChanged"]["casts"] if line.startswith("{\"CastsChanged") else [json(line)["CastStartedOrChanged"]["cast"]]
            for i in casts:
                if line.startswith("{\"CastStartedOrChanged"):
                    if not i["session_id"] in Niri.seen_sessions:
                        if i["pw_node_id"] == None: continue
                        Niri.seen_sessions.append(i["session_id"])
                        continue
                if not i["is_active"]: Niri.request("Action", { "StopCast": { "session_id": i["session_id"] } })
        GLib.timeout_add(50, reader.read_line_async, *(GLib.PRIORITY_DEFAULT, None, Niri.read_line_async))

class Wayfire:
    def __init__(self):
        super().__init__()
        try:
            self.__class__.connection = connection = Gio.SocketClient().connect(Gio.UnixSocketAddress.new(GLib.getenv("WAYFIRE_SOCKET")))
        except:
            print("Could not connect to Wayfire")
            return
        data = '{"method": "window-rules/events/watch", "data": {"events": ["plugin-activation-state-changed"]}}'.encode()
        connection.get_output_stream().write(len(data).to_bytes(4, byteorder="little"))
        connection.get_output_stream().write(data)
        connection.get_output_stream().close()
        Wayfire.read()

    @staticmethod
    def do_get_number(a, r):
        n = int.from_bytes(a.read_bytes_finish(r).get_data(), byteorder="little")
        Wayfire.connection.get_input_stream().read_bytes_async(n, GLib.PRIORITY_LOW, None, Wayfire.read)

    @staticmethod
    def read(a=None, r=None):
        message = a.read_bytes_finish(r).get_data().decode() if a and r else ""
        if "event" in message and '"plugin":"scale"' in message:
            WM.is_overview = '"state":true' in message
        Wayfire.connection.get_input_stream().read_bytes_async(4, GLib.PRIORITY_LOW, None, Wayfire.do_get_number)

class WM(GObject.Object):
    is_overview = GObject.Property(type=bool, default=False)

WM = WM()

class ImageCopy:
    sessions = []
    def __init__(self):
        n = "zwlr_screencopy_manager_v1"
        f = WlInterface(n.replace("manager", "frame"), version=3, requests=[("copy", "o", WlInterface.types("buffer")), ("destroy", ""), ("copy_with_damage", "o", WlInterface.types("buffer"))], events=[("buffer", "uuuu"), ("flags", "u"), ("ready", "uuu"), ("failed", ""), ("damage", "uuuu"), ("linux_dmabuf", "uuu"), ("buffer_done", "")])

        ImageCopy.manager = Wayland.bind(WlInterface(n, version=3, requests=[("capture_output", "nio", WlInterface.types(f.name.decode(), None, "output")), ("capture_output_region", "nioiiii", WlInterface.types(f.name.decode(), None, "output", None, None, None, None)), ("destroy", "")]))
        if ImageCopy.manager:
            ImageCopy.shm = Wayland.bind(WlInterface["shm"], force=True)

        n = "zwp_linux_dmabuf_v1"
        version = 4 if Wayland.interfaces.get(n, (0, 0))[1] == 4 else 6
        req = [("destroy", ""), ("add", "huuuuu"), ("create", "iiuu"), ("create_immed", "niiuu", WlInterface.types("buffer"))]
        if version == 6: req.append(("set_sampling_device", "a"))
        p = WlInterface.types(WlInterface(n.replace("dmabuf", "buffer_params"), requests=req, events=[("created", "n", WlInterface.types("buffer")), ("failed", "")], version=version).name.decode())
        f = WlInterface(n.replace("v1", "feedback_v1"), requests=[("destroy", "")], events=[("done", ""), ("format_table", "hu"), ("main_device", "a"), ("tranche_done", ""), ("tranche_target_device", "a"), ("tranche_formats", "a"), ("tranche_flags", "u")], version=version)
        if gbm:
            ImageCopy.dmabuf = Wayland.bind(WlInterface(n, requests=[("destroy", ""), ("create_params", "n", p), ("get_default_feedback", "n", WlInterface.types(f)), ("get_surface_feedback", "no", WlInterface.types(f, "surface"))], events=[("format", "u"), ("modifier", "uuu")], version=version), force=True)
        n = "ext_foreign_toplevel_list_v1"
        handle = WlInterface(n.replace("list", "handle"), requests=[("destroy", "")], events=[("closed", ""), ("done", ""), ("title", "s"), ("app_id", "s"), ("identifier", "s")])
        ImageCopy.toplevel_list = WlInterface(n, requests=[("stop", ""), ("destroy", "")], events=[("toplevel", "n", WlInterface.types(n.replace("list", "handle"))), ("finished", "")])
        capture = n = "ext_image_capture_source_v1"
        WlInterface(n, requests=[("destroy", "")])
        ImageCopy.output_capture = Wayland.bind(WlInterface(n.replace("image", "output_image").replace("v1", "manager_v1"), requests=[("create_source", "no", WlInterface.types(n, "output")), ("destroy", "")]))
        ImageCopy.toplevel_capture = Wayland.bind(WlInterface(n.replace("image", "foreign_toplevel_image").replace("v1", "manager_v1"), requests=[("create_source", "no", WlInterface.types(n, handle)), ("destroy", "")]))
        n = "ext_image_copy_capture_manager_v1"
        f = WlInterface(n.replace("manager", "frame"), requests=[("destroy", ""), ("attach_buffer", "o", WlInterface.types("buffer")), ("damage_buffer", "iiii"), ("capture", "")], events=[("transform", "u"), ("damage", "iiii"), ("presentation_time", "uuu"), ("ready", ""), ("failed", "u")])
        WlInterface(n.replace("manager", "session"), requests=[("create_frame", "n", WlInterface.types(f)), ("destroy", "")], events=[("buffer_size", "uu"), ("shm_format", "u"), ("dmabuf_device", "a"), ("dmabuf_format", "ua"), ("done", ""), ("stopped", "")])
        WlInterface(n.replace("manager", "cursor_session"), requests=[("destroy", ""), ("get_capture_session", "n", WlInterface.types(n.replace("manager", "session")))], events=[("enter", ""), ("leave", ""), ("position", "ii"), ("hotspot", "ii")])
        ImageCopy.capture_manager = Wayland.bind(WlInterface(n, requests=[("create_session", "nou", WlInterface.types(n.replace("manager", "session"), capture)), ("create_pointer_cursor_session", "noo", WlInterface.types(n.replace("manager", "cursor_session"), capture, "pointer")), ("destroy", "")]))

    @staticmethod
    def get_crop(W=0, H=0, w=0, h=0, x=-1, y=-1):
        if (x != -1 or y != -1) and w and h:
            crop = f" videocrop left={x} top={y} right={max(0, W - x - w)} bottom={max(0, H - y - h)} !"
        else:
            crop = ""
        return crop

    @staticmethod
    def capture_frame(source=None, cursor=False, add_user=True, session=False):
        frame = None
        if not source:
            source = Gdk.Display.get_default().get_monitors()[0]
        if getattr(ImageCopy, "capture_manager", False):
            if session:
                existing = False
            else:
                existing = session = session or next((i for i in ImageCopy.sessions if i["Source"] == source and i["Show Cursor"] == cursor), False)
            if session:
                if add_user:
                    session["Users"] += 1
            else:
                if isinstance(source, Gdk.Monitor) and getattr(ImageCopy, "output_capture", False):
                    s = ImageCopy.output_capture.create_source(gtk_get_pointer(source, "gdk_wayland_monitor_get_wl_output"))
                elif getattr(source, "identifier", None) and getattr(ImageCopy, "toplevel_capture", False):
                    s = ImageCopy.toplevel_capture.create_source(source)
                else: return frame
                session = {"Source": source, "Session": ImageCopy.capture_manager.create_session(s, int(cursor)), "Show Cursor": cursor, "Users": 1}
                s.destroy()
                ImageCopy.sessions.append(session)
                session["Session"].dispatcher(ImageCopy.session_dispatcher)
            if not getattr(session["Session"], "buffer", None):
                Gdk.Display.get_default().sync()
                if not getattr(session["Session"], "format", None):
                    session["Session"].destroy()
                    return frame
                if getattr(ImageCopy, "dmabuf", False) and gbm and getattr(session["Session"], "dmabuf_device", None):
                    ImageCopy.device(device=session["Session"].dmabuf_device)
                    if GBM_DEVICE:
                        session["Session"].buffer = ImageCopy.create_dmabuf(format=session["Session"].format, height=session["Session"].height, width=session["Session"].width)
                if not getattr(session["Session"], "buffer", None):
                    session["Session"].buffer = ImageCopy.create_shm_buffer(format=session["Session"].format, height=session["Session"].height, width=session["Session"].width, stride=session["Session"].width * 4)
            frame = session["Session"].create_frame()
            frame.dispatcher(ImageCopy.frame_dispatcher)
            frame.width, frame.height, frame.format = session["Session"].width, session["Session"].height, session["Session"].format
            frame.capture_session = session["Session"]
            frame.attach_buffer(session["Session"].buffer)
            if not existing: frame.damage_buffer(0, 0, session["Session"].width, session["Session"].height)
            frame.capture()
        elif isinstance(source, Gdk.Monitor):
            frame = ImageCopy.manager.capture_output(int(cursor), gtk_get_pointer(source, "gdk_wayland_monitor_get_wl_output"))
            frame.dispatcher(ImageCopy.frame_dispatcher)
        return frame

    @staticmethod
    def create_shm_buffer(format=0, height=0, width=0, stride=0):
        if not Gst.is_initialized(): Gst.init()
        size = stride * height
        GstAllocators.ShmAllocator.init_once()
        allocator = GstAllocators.ShmAllocator.get()
        memory = Gst.Allocator.alloc(allocator, size, None)
        pool = ImageCopy.shm.create_pool(GstAllocators.fd_memory_get_fd(memory), size)
        buffer = pool.create_buffer(0, width, height, stride, format)
        buffer.data = Gst.Buffer.new()
        buffer.data.append_memory(memory)
        if format == 0:
            format = GstVideo.VideoFormat.BGRA
        elif format == 1:
            format = GstVideo.VideoFormat.BGRX
        else:
            format = GstVideo.video_dma_drm_fourcc_to_format(format)
        ImageCopy.add_video_meta(buffer.data, format, width, height, stride)
        pool.destroy()
        return buffer

    @staticmethod
    def add_video_meta(buffer, format, width, height, stride): GstVideo.buffer_add_video_meta_full(buffer, GstVideo.VideoFrameFlags.NONE, format, width, height, 1, [0, 0, 0, 0], [stride, 0, 0, 0])

    @staticmethod
    def device(device=False):
        global GBM_DEVICE
        try:
            GBM_DEVICE
        except NameError:
            l = next((i for i in list_dir("/dev/dri") if i.startswith("render")), False)
            if l:
                GBM_DEVICE = gbm.gbm_create_device(os_open(f"/dev/dri/{l}", O_RDWR | O_CLOEXEC))
            else:
                GBM_DEVICE = False

    @staticmethod
    def create_dmabuf(format=0, height=0, width=0):
        if not Gst.is_initialized(): Gst.init()
        allocator = GstAllocators.DmaBufAllocator.new()
        bo = gbm.gbm_bo_create(GBM_DEVICE, width, height, format, 16 | 4)
        fd = gbm.gbm_bo_get_fd(bo)
        stride = gbm.gbm_bo_get_stride(bo)
        params = ImageCopy.dmabuf.create_params()
        modifier = gbm.gbm_bo_get_modifier(bo)
        params.add(fd, 0, 0, stride, modifier >> 32, modifier & 0xFFFFFFFF)
        buffer = params.create_immed(width, height, format, 0)
        params.destroy()
        buffer.data = Gst.Buffer.new()
        buffer.data.append_memory(allocator.alloc_with_flags(allocator, fd, stride * height, 0))
        ImageCopy.add_video_meta(buffer.data, GstVideo.video_dma_drm_fourcc_to_format(format), width, height, stride)
        return buffer

    @staticmethod
    def session_dispatcher(proxy, event, args):
        if event == "buffer_size":
            proxy.width, proxy.height = args
        if event == "shm_format" and args:
            proxy.format = args[0]
        if event == "dmabuf_device" and args:
            if getattr(ImageCopy, "dmabuf", False) and gbm:
                if getattr(proxy, "format", None): del proxy.format
                proxy.dmabuf_device = args[0]
        if event == "dmabuf_format" and args:
            if getattr(proxy, "dmabuf_device", None) and not getattr(proxy, "format", None):
                proxy.format = args[0]
                proxy.modifier = args[-1]
        if event == "stopped":
            for i in [i for i in ImageCopy.sessions]:
                if i["Session"] == proxy: ImageCopy.sessions.remove(i)
            proxy.destroy()

    @staticmethod
    def toplevel_list_dispatcher(proxy, event, args):
        if event == "toplevel":
            toplevel = args[0]
            toplevel.screencast = proxy.screencast
            toplevel.dispatcher(ImageCopy.toplevel_dispatcher)
        if event == "finished":
            proxy.destroy()
            del proxy.screencast

    @staticmethod
    def toplevel_dispatcher(proxy, event, args):
        if event == "title":
            proxy.title = args[0]
        if event == "identifier":
            proxy.identifier = args[0]
        if event == "done":
            if all(hasattr(proxy, i) for i in ("screencast", "title", "identifier")):
                proxy.screencast.videos[unique_name(proxy.title, proxy.screencast.videos)] = proxy
        if event in ("closed", "done"):
            if getattr(proxy, "screencast", None): del proxy.screencast

    @staticmethod
    def frame_dispatcher(proxy, event, args):
        if not getattr(proxy, "do_ready", False): return proxy.destroy()
        if event == "buffer" and not hasattr(proxy, "format"):
            proxy.format, proxy.width, proxy.height, proxy.stride = args
            if gbm and getattr(ImageCopy, "dmabuf", False):
                ImageCopy.device()
                if GBM_DEVICE:
                    proxy.dmabuf = True
        elif event == "linux_dmabuf" and getattr(proxy, "dmabuf", False):
            if not hasattr(proxy, "buffer"):
                proxy.format, proxy.width, proxy.height = args
                proxy.buffer = ImageCopy.create_dmabuf(format=proxy.format, height=proxy.height, width=proxy.width)
            proxy.copy_with_damage(proxy.buffer)
        elif event == "buffer_done":
            if not getattr(proxy, "dmabuf", False):
                if not hasattr(proxy, "buffer"):
                    proxy.buffer = ImageCopy.create_shm_buffer(format=proxy.format, height=proxy.height, width=proxy.width, stride=proxy.stride)
                proxy.copy_with_damage(proxy.buffer)
        elif event == "failed":
            if args[0] == 2: ImageCopy.destroy_object(proxy)
            elif hasattr(proxy, "capture_session"):
                session = next((i for i in ImageCopy.sessions if i["Session"] == proxy.capture_session), False)
                if session:
                    ImageCopy.destroy_object(session["Session"].buffer)
                    del session["Session"].buffer
                    if hasattr(proxy, "buffer"): del proxy.buffer
                    if hasattr(proxy, "format"): del proxy.format
                    Task.invoke(ImageCopy.new_frame, proxy, session=session)
                else: ImageCopy.destroy_object(proxy)
        elif event == "ready":
            if hasattr(proxy, "do_ready") and hasattr(proxy, "buffer"): proxy.do_ready(proxy, proxy.buffer.data)
            elif hasattr(proxy, "do_ready") and hasattr(proxy, "capture_session") and hasattr(proxy.capture_session, "buffer"): proxy.do_ready(proxy, proxy.capture_session.buffer.data)
            ImageCopy.destroy_object(proxy)

    @staticmethod
    def destroy_object(o):
        if isinstance(o, Gst.Bin): MediaStream.destroy_pipeline(o)
        if hasattr(o, "pipeline"): ImageCopy.destroy_object(o.pipeline)
        if hasattr(o, "destroy"): o.destroy()
        if hasattr(o, "children") and hasattr(o, "proxy"): ImageCopy.destroy_object(o.proxy)
        if hasattr(o, "params"): o.params.destroy()
        if hasattr(o, "data"):
            if hasattr(o.data, "close"): o.data.close()
            if hasattr(o.data, "remove_all_memory"): o.data.remove_all_memory()
        if hasattr(o, "buffer"):
            if o.buffer:
                ImageCopy.destroy_object(o.buffer)
                o.buffer.destroy()
        if hasattr(o, "session") and o.session in ScreenCast.sessions:
            for i in ScreenCast.sessions[o.session].get("Handles", []): Portal.handle_dbus(m="Close", i="Session", path=i)
        if hasattr(o, "capture_session"):
            session = next((i for i in ImageCopy.sessions if i["Session"] == o.capture_session), False)
            if session:
                session["Users"] -= 1
                if not session["Users"]:
                    ImageCopy.sessions.remove(session)
                    ImageCopy.destroy_object(o.capture_session)
            else: ImageCopy.destroy_object(o.capture_session)
        for i in ("capture_session", "session", "buffer", "pipewire", "source", "prompt", "dmabuf", "data", "width", "height", "stride", "format", "do_ready"):
            if hasattr(o, i): delattr(o, i)

    @staticmethod
    def new_frame(proxy, **kwargs):
        attrs = dict((i, getattr(proxy, i)) for i in ("buffer", "session", "prompt", "dmabuf", "format", "do_ready") if hasattr(proxy, i))
        for i in ("capture_session", "buffer", "session", "prompt"):
            if hasattr(proxy, i): delattr(proxy, i)
        ImageCopy.destroy_object(proxy)
        frame = ImageCopy.capture_frame(add_user=False, **kwargs)
        for k, v in attrs.items(): setattr(frame, k, v)

    @staticmethod
    def get_caps(buffer):
        meta = GstVideo.buffer_get_video_meta(buffer)
        caps = Gst.Caps.from_string(f"video/x-raw,format={GstVideo.video_format_to_string(meta.format)},width={meta.width},height={meta.height},framerate=60/1")
        return caps

class Palette(Palette, Window):
    def __init__(self, color):
        super().__init__(title=self.__class__.__name__)
        self.set_content(Adw.ToolbarView(extend_content_to_top_edge=True, content=Gtk.Box(orientation=Gtk.Orientation.VERTICAL)))
        header = Adw.HeaderBar(show_title=False)
        header.pack_start(Button(icon_name="color-select", css_classes=["flat", "circular"], callback=self.__class__.do))
        self.get_content().add_top_bar(header)
        box = self.get_content().get_content()
        while box.get_first_child(): box.remove(box.get_first_child())
        for i in self.adjust_rgb(color):
            i = RGBA(i)
            if any(it.get_rgba().equal(i) for it in box): continue
            box.append(Gtk.ColorDialogButton(dialog=Gtk.ColorDialog(), rgba=i, vexpand=True, hexpand=True))
        self.set_default_size(210, 122 * len([i for i in box]))
        self.present()

    def adjust_rgb(self, r):
        c = rgb_to_hls(*RGBA.rgb(r, f=True))
        lightest = [min(1.0, i + 0.2) if n == 1 else i for n, i in enumerate(c)]
        light = [min(1.0, i + 0.1) if n == 1 else i for n, i in enumerate(c)]
        if not any(i >= 0.02 for i in (lightest[0] - light[0], lightest[1] - light[1], lightest[2] - light[2])):
            light = lightest
        dark = [max(0.0, i - 0.1) if n == 1 else i for n, i in enumerate(c)]
        darkest = [max(0.0, i - 0.2) if n == 1 else i for n, i in enumerate(c)]
        if not any(i >= 0.02 for i in (dark[0] - darkest[0], dark[1] - darkest[1], dark[2] - darkest[2])):
            dark = darkest
        if lightest[1] >= 0.8: self.add_css_class("dark")
        return (hls_to_rgb(*lightest), hls_to_rgb(*light), r, hls_to_rgb(*dark), hls_to_rgb(*darkest))

    @staticmethod
    def on_click(e, *args):
        self = e.get_widget().get_root()
        if isinstance(e, Gtk.GestureClick):
            n, x, y, signal = args
        else:
            x, y, signal = args
        if signal == "released": return
        b = e.get_current_button()
        w = self.pick(x, y, Gtk.PickFlags.DEFAULT)
        if w:
            w = w.get_ancestor(Gtk.ColorDialogButton)
        if not(b == 3 and isinstance(w, Gtk.ColorDialogButton)): return
        if Gdk.ModifierType.SHIFT_MASK in e.get_current_event_state():
            c = self.__class__.get_hex(w.get_rgba())
        else:
            c = w.get_rgba().to_string()
        Gdk.Display.get_default().get_clipboard().set(c)
        Toast(f"Copied {'HEX' if c.startswith('#') else 'RGB'}", timeout=2)

    @staticmethod
    def get_hex(rgba): return "#{:02x}{:02x}{:02x}".format(*RGBA.rgb(rgba)) if rgba.is_opaque() else "#{:02x}{:02x}{:02x}{:02x}".format(*RGBA.rgb(rgba, a=True))

    @staticmethod
    def on_key_pressed(e, v, kc, s):
        if v == Gdk.KEY_Escape:
            e.get_widget().close()
            return True

    @staticmethod
    def do_ready(proxy, buffer):
        c, d = proxy.function_data
        del proxy.function_data
        if c.is_cancelled(): return
        media = MediaStream(buffer, caps=ImageCopy.get_caps(buffer))
        media.sig = media.connect("invalidate-contents", Palette.media_changed, (c, d))

    def media_changed(media, d):
        if media.is_empty(): return
        media.disconnect(media.sig)
        paintable = media.get_current_image()
        if d[0].is_cancelled(): return
        s = Selector(function_data=(d, paintable), function=Palette.finish, single_pixel=True)
        s.cancellable = d[0]
        d[0].connect(s.close)
        Task.invoke(s.overlay.set_child, Gtk.Picture(paintable=paintable))
        Task.invoke(media.do_dispose)

    @staticmethod
    def finish(arg, d):
        data, paintable = d
        cancellable, data = data
        if cancellable.is_cancelled(): return
        if not arg: return cancellable.cancel()
        try:
            pixel = next(iter(Paintable.to_pixels(Paintable.crop(paintable, x=arg[1], y=arg[2], w=1, h=1))), [(0, 0, 0, 0)])[:3]
        except Exception as e:
            print("Palette:", e)
            return Palette.end(data)
        if isinstance(data, Gio.DBusMethodInvocation): data.return_value(GLib.Variant("(ua{sv})", (0, {"color": GLib.Variant("(ddd)", tuple(i / 255 for i in pixel))})))
        else: Palette(pixel)
        Task.invoke(cancellable.cancel)

    @staticmethod
    def end(data, handle=""):
        if isinstance(data, Gio.DBusMethodInvocation): data.return_value(GLib.Variant("(ua{sv})", (1, {})))
        elif hasattr(data, "close"): data.close()
        if handle: Request.remove(handle)

    @staticmethod
    def do(b=False, data=False, handle=""):
        if b: b.get_root().close()
        if Selector.get_all(): return Palette.end(data)
        frame = ImageCopy.capture_frame()
        if not frame: return Palette.end(data, handle=handle)
        frame.do_ready = Palette.do_ready
        cancellable = Gio.Cancellable.new()
        if handle:
            def f(): cancellable.cancel()
            Request.export(handle, f)
        def f(): Palette.end(data, handle=handle)
        cancellable.connect(f)
        frame.function_data = (cancellable, data)

class Screenshot:
    @staticmethod
    def do_ready(proxy, buffer):
        d = proxy.function_data
        del proxy.function_data
        media = MediaStream(buffer, caps=ImageCopy.get_caps(buffer))
        media.sig = media.connect("invalidate-contents", Screenshot.media_changed, d)

    @staticmethod
    def media_changed(media, d):
        if media.is_empty(): return
        media.disconnect(media.sig)
        paintable = media.get_current_image()
        cancellable, data, interactive = d
        if cancellable.is_cancelled(): return
        if interactive:
            s = Selector(copy=True, function_data=(cancellable, data, paintable), function=Screenshot.finish)
            Task.invoke(s.overlay.set_child, Gtk.Picture(paintable=paintable))
            s.cancellable = d[0]
            d[0].connect(s.close)
        else: Task.invoke(Screenshot.finish, True, (cancellable, data, paintable))
        Task.invoke(media.do_dispose)

    @staticmethod
    def finish(arg, d):
        cancellable, data, paintable = d
        if arg == False and isinstance(data, Gio.DBusMethodInvocation): return cancellable.cancel()
        file = Path(HOME, f"{GLib.DateTime.new_now_local().format('%Y%m%d%H%M%S')}.png")
        texture = None
        try:
            node = Paintable.crop(paintable, node=True) if arg == True else Paintable.crop(paintable, x=arg[1], y=arg[2], w=arg[3], h=arg[4], node=True)
            texture = Paintable.render_texture(node)
            if arg != True and arg[5] == True:
                Clipboard.set({"image/png": texture.save_to_png_bytes().get_data()})
                file = None
            else: texture.save_to_png(file)
        except Exception as e: print("Screenshot:", e)
        if isinstance(data, Gio.DBusMethodInvocation):
            Notification(app=INFO["ID"], title="Screenshot", description=f"{file}\ncopied to clipboard" if file else "Copied to clipboard", display=texture)
            if file:
                file = Gio.File.new_for_path(file)
                if getattr(Clipboard, "data_control_device", None): Clipboard.set({"text/uri-list": file.get_uri().encode()})
                else:
                    Gdk.Display.get_default().get_clipboard().set(Gdk.FileList.new_from_list([file]))
                    Gdk.Display.get_default().flush()
                if data.get_object_path().endswith("Shell"): Task.invoke(data.return_value, GLib.Variant("(s)", (file.get_path(),)))
                else: Task.invoke(data.return_value, GLib.Variant("(ua{sv})", (0, {"uri": GLib.Variant("s", file.get_uri())})))
        Task.invoke(cancellable.cancel)

    @staticmethod
    def end(data=False, handle=""):
        if isinstance(data, Gio.DBusMethodInvocation):
            if data.get_object_path().endswith("Shell"): data.return_value(GLib.Variant("(s)", ("",)))
            else: data.return_value(GLib.Variant("(ua{sv})", (1, {})))
        if handle: Request.remove(handle)

    @staticmethod
    def do(data=None, interactive=False, handle=""):
        frame = ImageCopy.capture_frame()
        if not frame: return
        cancellable = Gio.Cancellable.new()
        if handle:
            def f(): cancellable.cancel()
            Request.export(handle, f)
        def f(): Screenshot.end(data, handle=handle)
        cancellable.connect(f)
        frame.do_ready = Screenshot.do_ready
        frame.function_data = (cancellable, data, interactive)

class Player(Window):
    players = []
    signals = []
    current = 0
    loops = {"None": "consecutive", "Track": "repeat-song", "Playlist": "repeat"}
    properties_iface = "org.freedesktop.DBus.Properties"
    iface = "org.mpris.MediaPlayer2"
    playback = GObject.Property(type=Gtk.Button)
    previous = GObject.Property(type=Gtk.Button)
    loop = GObject.Property(type=Gtk.Button)
    volume_button = GObject.Property(type=VolumeButton)
    speed_button = GObject.Property(type=SpeedButton)
    shift = GObject.Property(type=Gtk.Button)
    unshift = GObject.Property(type=Gtk.Button)
    shuffle = GObject.Property(type=Gtk.ToggleButton)
    next = GObject.Property(type=Gtk.Button)
    empty = GObject.Property(type=Adw.StatusPage)
    controls = GObject.Property(type=Gtk.CenterBox)
    cover = GObject.Property(type=Gtk.Picture)
    default_cover = GObject.Property(type=Gdk.Paintable)
    spinner = GObject.Property(type=Gdk.Paintable)

    @GObject.Property(type=float, flags=GObject.ParamFlags.READWRITE)
    def volume(self): return self._volume

    @volume.setter
    def volume(self, value):
        self._volume = value
        if not Player.players or self.updating or not self.volume_button.get_mapped(): return
        if SESSION: Gio.DBusProxy.new_sync(SESSION, Gio.DBusProxyFlags.NONE, None, Player.players[Player.current], Player.path, Player.properties_iface, None).call_sync("Set", GLib.Variant("(ssv)", (Player.player_iface, "Volume", GLib.Variant("d", value))), Gio.DBusCallFlags.NONE, 5000, None)

    @GObject.Property(type=float, flags=GObject.ParamFlags.READWRITE, minimum=-10.0, maximum=10.0)
    def speed(self): return self._speed

    @speed.setter
    def speed(self, value):
        self._speed = value
        if not Player.players or self.updating or not self.speed_button.get_mapped(): return
        if SESSION: Gio.DBusProxy.new_sync(SESSION, Gio.DBusProxyFlags.NONE, None, Player.players[Player.current], Player.path, Player.properties_iface, None).call_sync("Set", GLib.Variant("(ssv)", (Player.player_iface, "Rate", GLib.Variant("d", value))), Gio.DBusCallFlags.NONE, 5000, None)

    def __init__(self):
        global Player
        Player = self
        self.updating = False
        self._speed = self._volume = 0.0
        super().__init__()
        self.add_css_class("player")
        try:
            self.default_cover = Gtk.Svg.new_from_resource("/org/gtk/libgtk/icons/folder-music-symbolic.svg")
        except:
            self.default_cover = Gtk.IconPaintable.new_for_file(Gio.File.new_for_path("/usr/share/icons/Adwaita/symbolic/places/folder-music-symbolic.svg"), 1, 1)
        self.spinner = Adw.SpinnerPaintable.new(self)
        self.set_properties(title="Player", hide_on_close=True, default_width=360, default_height=364)
        centerbox = Gtk.Box(valign=Gtk.Align.END, halign=Gtk.Align.CENTER, hexpand=True)
        self.backward = Button(css_classes=("flat",), callback=self.__class__.callback, icon_name="media-seek-backward", tooltip_text="Backward")
        self.forward = Button(css_classes=("flat",), callback=self.__class__.callback, icon_name="media-seek-forward", tooltip_text="Forward")
        self.playback = Button(css_classes=("flat", "circular", "playback"), callback=self.__class__.callback, bindings=((None, "tooltip-text", None, "icon-name", None, PlaybackButton.icon_bind),))
        self.previous = Button(css_classes=("flat",), callback=self.__class__.callback, icon_name="media-skip-backward", tooltip_text="Previous")
        self.next = Button(css_classes=("flat",), callback=self.__class__.callback, icon_name="media-skip-forward", tooltip_text="Next")
        for i in (self.previous, self.backward, self.forward, self.next): i.add_css_class(i.get_tooltip_text().lower())
        for i in (self.previous, self.playback, self.next): centerbox.append(i)
        leftbox, rightbox = [Gtk.Box(orientation=Gtk.Orientation.VERTICAL, valign=Gtk.Align.END) for _ in range(2)]
        self.shuffle = Button(t=Gtk.ToggleButton, icon_name="media-playlist-shuffle", css_classes=("flat",), tooltip_text="Shuffle", callback=self.__class__.callback)
        self.volume_button = VolumeButton(media=self)
        self.speed_button = SpeedButton(media=self)
        for i in (self.volume_button, self.speed_button, self.backward): leftbox.append(i)
        self.loop = Button(css_classes=("flat",), callback=self.__class__.callback, tooltip_text="None", bindings=((None, "tooltip-text", None, "icon-name", None, self.__class__.update_loop_icon_name),))
        self.unshift = Button(css_classes=("flat",), callback=self.__class__.callback, icon_name="go-previous", tooltip_text="Previous Player")
        self.shift = Button(css_classes=("flat",), callback=self.__class__.callback, icon_name="go-next", tooltip_text="Next Player")
        self.shift.bind_property("visible", self.unshift, "visible", DEFAULT_BIND)
        for i in (self.shuffle, self.loop, self.forward): rightbox.append(i)
        self.controls = Gtk.CenterBox(css_name="controls", valign=Gtk.Align.END, start_widget=leftbox, center_widget=centerbox, end_widget=rightbox)
        self.cover = Gtk.Picture(content_fit=Gtk.ContentFit.COVER)
        overlay = Gtk.Overlay(child=self.cover)
        overlay.add_overlay(self.controls)
        self.controls.bind_property("visible", self.cover, "visible", DEFAULT_BIND)
        self.empty = Adw.StatusPage(icon_name="folder-music-symbolic", title="Nothing Playing...")
        self.empty.bind_property("visible", self.controls, "visible", INVERT_BIND)
        overlay.add_overlay(self.empty)
        self.set_content(Gtk.WindowHandle(child=overlay))
        header = Gtk.CenterBox(valign=Gtk.Align.START, start_widget=self.unshift, center_widget=Adw.WindowTitle(), end_widget=self.shift)
        self.bind_property("title", header.get_center_widget(), "title", DEFAULT_BIND)
        overlay.add_overlay(header)
        self.__class__.player_iface = self.__class__.iface + ".Player"
        self.__class__.path = "/" + self.__class__.iface.replace(".", "/")
        self.sync()

    @classmethod
    def sync(cls):
        if Settings.player_agent:
            if SESSION:
                proxy = Gio.DBusProxy.new_sync(SESSION, Gio.DBusProxyFlags.NONE, None, "org.freedesktop.DBus", "/org/freedesktop/DBus", "org.freedesktop.DBus", None)
                res = proxy.call_sync("ListNames", None, Gio.DBusCallFlags.NONE, -1, None)
                names = res.unpack()[0]
                for n in names:
                    if n.startswith(Player.iface + ".") and n not in cls.players: cls.players.append(n)
                cls.signals.append(SESSION.signal_subscribe(None, "org.freedesktop.DBus", "NameOwnerChanged", "/org/freedesktop/DBus", None, Gio.DBusSignalFlags.NONE, cls.on_name_owner_changed))
                cls.signals.append(SESSION.signal_subscribe(None, "org.freedesktop.DBus.Properties", "PropertiesChanged", Player.path, None, Gio.DBusSignalFlags.NONE, cls.properties_changed))
        elif SESSION:
            for i in cls.signals: SESSION.signal_unsubscribe(i)
            cls.signals = []
            cls.players = []

    @staticmethod
    def on_key_pressed(e, v, c, s):
        if v == Gdk.KEY_Escape: e.get_widget().get_root().set_visible(False)

    @staticmethod
    def callback(b, p=None):
        self = b.get_root()
        if self.updating: return
        if b in (self.previous, self.backward, self.forward, self.next): call(i=PL_ID, m=b.get_tooltip_text())
        if b == self.playback: call(i=PL_ID, m="PlayPause")
        if b == self.shift: call(i=PL_ID, m="Shift")
        if b == self.unshift: call(i=PL_ID, m="Unshift")
        if b == self.loop: call(i=PL_ID, m="Loop")
        if b.get_visible() and b == self.shuffle: call(i=PL_ID, m="Shuffle")

    @staticmethod
    def update_loop_icon_name(b, v): return "media-playlist-" + next((f for s, f in Player.loops.items() if s == v), "")

    @staticmethod
    def do():
        Player.update(force=True)
        if Player.get_mapped(): Player.set_visible(False)
        else: Player.present()

    @staticmethod
    def on_name_owner_changed(conn, sender, signal, path, iface, params):
        old_owner, new_owner = params.unpack()[1:3]
        name = params.unpack()[0]
        if not name.startswith(Player.iface + "."): return
        if new_owner:
            if name not in Player.players: Player.players.append(name)
        else:
            if name in Player.players:
                if Player.players.index(name) == Player.current:
                    Player.current = 0
                Player.players.remove(name)
        Task.invoke(Player.update)

    @staticmethod
    def finish_func(paintable): Player.cover.set_paintable(paintable)

    @staticmethod
    def properties_changed(*args): Task.invoke(Player.update)

    @staticmethod
    def update(*_, force=False):
        if not force and not Player.get_mapped(): return
        self = Player
        self.empty.set_visible(not bool(Player.players))
        if self.empty.get_visible(): return
        current = Player.players[Player.current]
        props = Gio.DBusProxy.new_sync(SESSION, Gio.DBusProxyFlags.NONE, None, current, Player.path, Player.properties_iface, None).call_sync("GetAll", GLib.Variant("(s)", (Player.player_iface,)), Gio.DBusCallFlags.NONE, 5000, None) if SESSION else None
        if not props: return
        self.updating = True
        props = props[0]
        u = props.get("Metadata", {}).get("mpris:artUrl", False)
        self.cover.remove_css_class("default")
        if u:
            if not (self.cover.get_paintable() and getattr(self.cover.get_paintable(), "uri", "") == u):
                self.cover.set_paintable(self.spinner)
                PaintableTask(func=self.__class__.finish_func, uri=u)
        else:
            self.cover.set_paintable(self.default_cover)
            self.cover.add_css_class("default")
        self.volume_button.set_visible("Volume" in props)
        self._volume = props.get("Volume", 0.0)
        self.notify("volume")
        self.speed_button.set_visible("Rate" in props and not (props.get("MinimumRate", 1.0) == props.get("MaximumRate", 1.0)))
        self._speed = props.get("Rate", 0.0)
        self.notify("speed")
        self.previous.set_sensitive(props.get("CanGoPrevious", False))
        self.next.set_sensitive(props.get("CanGoNext", False))
        self.loop.set_visible("LoopStatus" in props)
        self.loop.set_tooltip_text(props.get("LoopStatus", "None"))
        self.shuffle.set_visible("Shuffle" in props)
        self.shuffle.set_active(props.get("Shuffle", False))
        self.shift.set_visible(len(Player.players) > 1)
        self.playback.set_sensitive(props.get("CanPause", False) and props.get("CanPlay", False))
        self.playback.set_tooltip_text(PlaybackButton.playing_bind2(None, props.get("PlaybackStatus", None) == "Playing"))
        self.set_title(props.get("Metadata", {}).get("xesam:title", "Player"))
        self.updating = False

    @staticmethod
    def handle_dbus(dbus=None, connection=None, sender=None, path=None, i="", m="", p=None, inv=None):
        if not Player.players: return inv.return_value(None) if inv else None
        if m == "Shift":
            Player.current += 1
            if Player.current >= len(Player.players):
                Player.current = 0
        if m == "Unshift":
            if Player.current == 0:
                Player.current = len(Player.players) - 1
            else:
                Player.current -= 1
        else:
            while Player.current >= len(Player.players):
                Player.current -= 1
        current = Player.players[Player.current]
        if m.startswith(("Play", "Pause", "Next", "Previous")) and SESSION:
            try: Gio.DBusProxy.new_sync(SESSION, Gio.DBusProxyFlags.NONE, None, current, Player.path, Player.player_iface, None).call_sync(m, None, Gio.DBusCallFlags.NONE, 5000, None)
            except Exception as e:
                if " is not available now" in str(e): pass
                else: print(e)
        elif not "hift" in m and SESSION:
            props = Gio.DBusProxy.new_sync(SESSION, Gio.DBusProxyFlags.NONE, None, current, Player.path, Player.properties_iface, None).call_sync("GetAll", GLib.Variant("(s)", (Player.player_iface,)), Gio.DBusCallFlags.NONE, 5000, None)
            if not props: return
            props = props[0]
            if m == "Shuffle" and m in props: Gio.DBusProxy.new_sync(SESSION, Gio.DBusProxyFlags.NONE, None, current, Player.path, Player.properties_iface, None).call_sync("Set", GLib.Variant("(ssv)", (Player.player_iface, m, GLib.Variant("b", not props[m]))), Gio.DBusCallFlags.NONE, 5000, None)
            if m.startswith("Volume") and "Volume" in props: Gio.DBusProxy.new_sync(SESSION, Gio.DBusProxyFlags.NONE, None, current, Player.path, Player.properties_iface, None).call_sync("Set", GLib.Variant("(ssv)", (Player.player_iface, "Volume", GLib.Variant("d", props["Volume"] + (-0.05 if m.endswith("Down") else +0.05)))), Gio.DBusCallFlags.NONE, 5000, None)
            if m == "Loop" and "LoopStatus" in props:
                l = tuple(Player.loops.keys())
                n = l.index(props["LoopStatus"]) + 1
                if n >= len(l):
                    n = 0
                Gio.DBusProxy.new_sync(SESSION, Gio.DBusProxyFlags.NONE, None, current, Player.path, Player.properties_iface, None).call_sync("Set", GLib.Variant("(ssv)", (Player.player_iface, "LoopStatus", GLib.Variant("s", l[n]))), Gio.DBusCallFlags.NONE, 5000, None)
            if m in ("Backward", "Forward") and "Position" in props and props.get("CanSeek", True) == True:
                track = props.get("Metadata", {}).get("mpris:trackid", "/org/mpris/MediaPlayer2/TrackList/NoTrack")
                v = props["Position"] + (-2e6 if m == "Backward" else 2e6)
                p = Gio.DBusProxy.new_sync(SESSION, Gio.DBusProxyFlags.NONE, None, current, Player.path, Player.player_iface, None)
                if track.startswith("/org/mpris/MediaPlayer2/webkit"): p.call_sync("Seek", GLib.Variant("(x)", (v,)), Gio.DBusCallFlags.NONE, 5000, None)
                else: p.call_sync("SetPosition", GLib.Variant("(ox)", ("/org/mpris/MediaPlayer2/TrackList/NoTrack", v)), Gio.DBusCallFlags.NONE, 5000, None)
        Task.invoke(Player.update)
        return inv.return_value(None) if inv else None

class Vault(ListObject):
    gocryptfs = False

    name = GObject.Property(type=str)
    prompt_at_startup = GObject.Property(nick="Prompt at startup", type=bool, default=True)

    @GObject.Property(nick="Cypher Directory", type=str)
    def cypherdir(self): return getattr(self, "_cypherdir", "")

    @cypherdir.setter
    def cypherdir(self, value):
        old = self.cypherdir if hasattr(self, "_cypherdir") else False
        self._cypherdir = value
        if old != False and self in Vault.list:
            App.default.data.update(table="Vaults", column="Cypher Directory", value=self.cypherdir, conditions="\"Cypher Directory\" = ?", conds=(old,))
            Vault.sync_all()

    mountpoint = GObject.Property(type=str)

    allow_other = GObject.Property(nick="Allow other users to access the mount", type=bool, default=True)
    idle = GObject.Property(nick="Unmount automatically after specified idle duration", type=str)
    config = GObject.Property(nick="Custom path to config file", type=str)
    ctlsock = GObject.Property(nick="Create control socket at location", type=str)
    passfile = GObject.Property(nick="Read password from plain text file(s)", type=str)
    fsck = GObject.Property(nick="Check filesystem integrity", type=bool, default=False)
    masterkey = GObject.Property(nick="Mount with explicit master key instead of password", type=bool, default=False)
    nonempty = GObject.Property(nick="Allow mounting over non-empty directory", type=bool, default=False)
    ro = GObject.Property(nick="Mount read-only", type=bool, default=False)
    exec = GObject.Property(nick="Allow executables", type=bool, default=False)

    properties = ["name", "prompt_at_startup", "cypherdir", "mountpoint", "passfile", "allow_other", "idle", "config", "ctlsock", "fsck", "masterkey", "nonempty", "ro", "exec"]

    is_locked = GObject.Property(type=bool, default=True)

    @staticmethod
    def changed(self, p):
        if not self in Vault.list: return
        name = p.get_name().replace("-", "_")
        if not name in self.__class__.properties: return
        v = getattr(self, name, None)
        p = p.get_nick() or name.title().replace("_", " ")
        App.default.data.update(table="Vaults", column=p, value=v, conditions="\"Cypher Directory\" = ?", conds=(self.cypherdir, ))

    @staticmethod
    def items_changed(l, *_):
        App.default.data.table_clear("Vaults")
        for i in l:
            v = i.to_dict()
            App.default.data.new(table="Vaults", names=tuple(v.keys()), values=tuple(v.values()))

    def sync_all():
        if not len(Vault.list): return
        for i in Vault.list:
            i.is_locked = True
        mounts = {}
        for line in Spawner("cat /proc/mounts").output.strip().splitlines():
            fields = line.split()
            if len(fields) >= 3 and fields[2] == "fuse.gocryptfs":
                fields = [literal_eval(f'"{i}"') for i in fields[:2]]
                mounts[fields[0]] = fields[1]
        for k, v in mounts.items():
            f = Vault.list[k]
            if f:
                f.is_locked = False
        return mounts

    def unlock(self, sync_all=True):
        if sync_all: Vault.sync_all()
        if not self.cypherdir: return Notification(app=INFO["ID"], title=f"{self.name} vault error", description="No cypher directory set", display="system-lock-screen-symbolic")
        if not self.mountpoint: return Notification(app=INFO["ID"], title=f"{self.name} vault error", description="No mountpoint set", display="system-lock-screen-symbolic")
        if self.passfile: self.do_unlock()
        else:
            p = EntryPrompt(callback=self.__class__.prompt_unlock, heading=f"Unlock {self.name or 'Unnamed'}", password=True)
            p.vault = self
            if self.masterkey: p.get_extra_child().set_property("placeholder-text", "Master Key")
            p.present()

    @staticmethod
    def prompt_unlock(p):
        vault = p.vault
        p.vault = None
        Task(vault.do_unlock, p.get_extra_child().get_text()).start()

    def do_unlock(self, p=None):
        if not self.is_locked: return
        init = False
        command = [Vault.gocryptfs, "-nosyslog"]
        if not exists(self.cypherdir):
            Notification(app=INFO["ID"], title=f"Vault {self.name}", description="Creating cypher directory", display="system-lock-screen-symbolic")
            make_dirs(self.cypherdir)
        if not exists(self.mountpoint):
            Notification(app=INFO["ID"], title=f"Vault {self.name}", description="Creating mountpoint directory", display="system-lock-screen-symbolic")
            make_dirs(self.mountpoint)
        config = self.config or Path(self.cypherdir, "gocryptfs.conf")
        if self.config:
            command.append("-config")
            command.append(self.config)
        if not exists(config):
            if list_dir(self.cypherdir): return Notification(app=INFO["ID"], title=f"Vault {self.name} error", description="Config file not found and cypher directory not empty", display="system-lock-screen-symbolic")
            init = True
        if self.passfile:
            command.append("-passfile")
            command.append(self.passfile)
        else:
            if self.masterkey and not init:
                command.append("-masterkey")
                command.append(p)
        if not init:
            if self.idle: command.extend(("-idle", self.idle))
            if self.ctlsock: command.extend(("-ctlsock", self.ctlsock))
            if self.fsck: command.append("-fsck")
            if self.nonempty: command.append("-nonempty")
            if self.allow_other: command.append("-allow_other")
            if self.exec: command.append("-exec")
            if self.ro: command.append("-ro")
        if init: command.append("-init")
        command.append(self.cypherdir)
        if not init:
            command.append(self.mountpoint)
            if not self.nonempty and list_dir(self.mountpoint): return Notification(app=INFO["ID"], title=f"Vault {self.name} error", description="Mountpoint not empty", display="system-lock-screen-symbolic")
        password = (p or "")
        def r(spawner, text):
            if any(i in text for i in ("Decrypting master key", "-allow_other\" is set", "syslog delivery error")) or not text: return
            if "Password:" in text:
                spawner.write(password)
                return
            elif "Repeat:" in text:
                spawner.write(password)
                return
            elif "Your master key is" in text:
                print(text)
                text = "".join([i for i in text.split("master key is:", 1)[-1].split("[2m", 1)[-1].split("[0m", 1)[0][:-1] if i.isdigit() or i == "-" or i in ascii_lowercase])
                box = Gtk.Box(css_name="master-key", valign=Gtk.Align.CENTER, orientation=Gtk.Orientation.VERTICAL)
                box.append(Gtk.Label(css_classes=["title-1"], label="Your master key is"))
                box.append(Gtk.Label(justify=Gtk.Justification.CENTER, selectable=True, css_classes=["title-4"], label=text, wrap=True, wrap_mode=Pango.WrapMode.WORD_CHAR))
                box.append(Gtk.Label(justify=Gtk.Justification.CENTER, css_classes=["title-2"], label="Write it down somewhere\nThis will not be shown again"))
                d = Adw.Dialog(child=Gtk.WindowHandle(child=box), content_width=420, content_height=80)
                d.add_css_class("vaults")
                d.present()
                return
            elif "mounted and ready" in text: return True
            elif "passfile: could not read" in text:
                text = "Could not read from passfile"
            elif "Password incorrect" in text:
                text = "Password incorrect"
            elif "Could not parse master key" in text:
                text = "Master key incorrect"
            elif "invalid duration" in text:
                text = "Invalid idle duration"
            elif "annot open config file" in text:
                text = "Cannot open config file"
            elif "password is empty" in text:
                text = "Empty password"
            if text: self.error(text)
            return True
        Spawner(command, r, pty=True)
        if init: Task.invoke(self.do_unlock)
        else: Task.invoke(Vault.sync_all)

    def error(self, e): Notification(app=INFO["ID"], title=f"Vault {self.name} error", description=e, display="system-lock-screen-symbolic")

    def lock(self):
        if not self.is_locked:
            for k, v in Vault.sync_all().items():
                if k == self.cypherdir:
                    try: Spawner(f"fusermount3 -u \"{v}\"")
                    except Exception as e: print("Vault:", e)
        Vault.sync_all()

    @staticmethod
    def new(*_): Vault.edit()

    def edit(self=None):
        vault = self or Vault()
        page = GroupsPage()
        group = Adw.PreferencesGroup(title="Vault")
        page.add(group)
        r = Adw.EntryRow(title="Name")
        vault.bind_property("name", r, "text", SYNC_BIND)
        group.add(r)
        r = Adw.SwitchRow(title="Prompt at startup")
        vault.bind_property("prompt-at-startup", r, "active", SYNC_BIND)
        group.add(r)
        group = Adw.PreferencesGroup(title="Path")
        page.add(group)
        for i in ("cypherdir", "mountpoint"):
            r = Adw.EntryRow(title=getattr(Vault, i).nick or i.title())
            if i == "cypherdir" and self:
                r.set_properties(text=vault.cypherdir, show_apply_button=True)
                r.connect("apply", self.__class__.do_change_name)
            else: vault.bind_property(i, r, "text", SYNC_BIND)
            r.add_suffix(Button(icon_name="document-open", valign=Gtk.Align.CENTER, css_classes=["flat"], tooltip_text="Select Folder", callback=Vault.select_folder))
            group.add(r)
        group = Adw.PreferencesGroup(title="Other")
        page.add(group)
        for i in ("idle", "config", "passfile", "ctlsock", "fsck", "masterkey", "nonempty", "allow_other", "ro", "exec"):
            prop = getattr(Vault, i)
            t = prop.type.name
            title = prop.nick or i.replace("_", " ").title()
            if t == "gchararray":
                r = Adw.EntryRow()
                vault.bind_property(i.replace("_", "-"), r, "text", SYNC_BIND)
            elif t == "gboolean":
                r = Adw.SwitchRow()
                vault.bind_property(i.replace("_", "-"), r, "active", SYNC_BIND)
            else: continue
            r.set_title(title)
            if i == "idle": r.set_tooltip_text("Durations are specified like \"500s\" or \"2h45m\"")
            if i == "allow_other": r.set_tooltip_text("Only works if user_allow_other is set in /etc/fuse.conf")
            group.add(r)
        toolbar = Adw.ToolbarView(content=page)
        toolbar.vault = vault
        header = Adw.HeaderBar()
        if self:
            header.pack_end(Button(icon_name="user-trash", tooltip_text="Delete", callback=Vault.delete))
            header.pack_end(Button(icon_name="document-edit", tooltip_text="Change Password", callback=Vault.change_password))
        else: header.pack_end(Button(icon_name="list-add", tooltip_text="Add", callback=Vault.do_add))
        toolbar.add_top_bar(header)
        title = "Edit" if self else "New"
        if Vaults.get_root() == Settings:
            page = Adw.NavigationPage(title=title, child=toolbar)
            Settings.get_content().push(page)
        else: Adw.ApplicationWindow(default_width=600, default_height=600, application=App.default, title=title, content=Adw.ToastOverlay(child=toolbar)).present()

    @staticmethod
    def do_change_name(r):
        text = r.get_text()
        t = r.get_ancestor(Adw.ToolbarView)
        if not hasattr(t, "vault"): return
        if Vault.list[text]: return Toast(f"{text} already exists!")
        t.vault.cypherdir = text

    @staticmethod
    def change_password(b):
        toolbar = b.get_ancestor(Adw.ToolbarView)
        if not hasattr(toolbar, "vault"): return
        g = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, css_name="passwords")
        p = Prompt(callback=Vault.do_change_password, heading="Change Password", extra_child=g)
        p.add_css_class("vaults")
        if not toolbar.vault.passfile: g.append(Gtk.PasswordEntry(placeholder_text="Master Key" if toolbar.vault.masterkey else "Password", show_peek_icon=True))
        g.append(Gtk.PasswordEntry(placeholder_text="New Password", show_peek_icon=True))
        p.vault = toolbar.vault
        p.present(b.get_root())

    @staticmethod
    def do_change_password(p):
        vault = p.vault
        p.vault = None
        data = []
        command = [Vault.gocryptfs, "-nosyslog", "-passwd"]
        if vault.config:
            command.append("-config")
            command.append(vault.config)
        if vault.passfile:
            command.append("-passfile")
            command.append(vault.passfile)
            data.append(p.get_extra_child().get_first_child().get_text())
        else:
            old, new = [i for i in p.get_extra_child()]
            if vault.masterkey:
                command.append("-masterkey")
                command.append(old.get_text())
                data.append(new.get_text())
            else:
                data.append(new.get_text())
                data.append(old.get_text())
        command.append(vault.cypherdir)
        vault.lock()
        if vault.masterkey:
            f = Path(vault.cypherdir, "gocryptfs.conf.bak")
            if exists(f): delete(f)
        def r(spawner, text):
            if "Please enter your new password." in text or "Repeat:" in text: spawner.write(data[0])
            elif "Password:" in text: spawner.write(data[1])
            if "passfile: could not read" in text:
                Toast("Could not read from passfile")
                return True
            if "Password changed" in text:
                Toast("Password changed")
                return True
            if "Password incorrect" in text:
                Toast("Password incorrect")
                return True
            if "Could not parse master key" in text or "Master key has length" in text:
                Toast("Master key incorrect")
                return True
            if "A copy of the old config file has been created at " in text:
                Toast("Password changed")
                delete(text.split(" at \"", 1)[-1].split("\"", 1)[0])
                return True
            if "Invalid cipherdir" in text:
                Toast("Invalid cipherdir")
                return True
            if "annot open config file" in text:
                Toast("Cannot open config file")
                return True
        Spawner(command, r, pty=True)

    @staticmethod
    def shutdown(data):
        for i in data:
            if hasattr(i, "shutdown"):
                try: i.shutdown(True)
                except: pass

    def get_unlocker(self):
        if self.passfile: return URIRow(title="Password File", multiple=False)
        elif self.masterkey: return Gtk.PasswordEntry(placeholder_text="Master Key", show_peek_icon=True)
        else: return Gtk.PasswordEntry(placeholder_text="Password", show_peek_icon=True)

    @staticmethod
    def delete(b):
        toolbar = b.get_ancestor(Adw.ToolbarView)
        if not hasattr(toolbar, "vault"): return
        p = Prompt(callback=Vault.do_delete, heading="Delete Vault?", body="This will not delete any files/folders")
        p.vault = toolbar.vault
        p.root = b.get_root()
        p.present(p.root)

    @staticmethod
    def do_delete(p):
        Vault.list.remove(p.vault)
        p.vault.lock()
        p.vault = None
        if p.root == Settings: p.root.get_content().pop()
        else: p.root.close()
        p.root = None

    @staticmethod
    def do_add(b):
        toolbar = b.get_ancestor(Adw.ToolbarView)
        if not hasattr(toolbar, "vault"): return
        if Vault.list[toolbar.vault.cypherdir]: return Toast(f"{toolbar.vault.cypherdir} already exists!")
        Vault.list.append(toolbar.vault)
        toolbar.vault.lock()
        toolbar.vault = None
        if b.get_root() == Settings: b.get_root().get_content().pop()
        else: b.get_root().close()

    @staticmethod
    def select_folder(b): Gtk.FileDialog().select_folder(Vaults.get_root(), None, Vault.do_select_folder, b)

    @staticmethod
    def do_select_folder(a, r, b):
        try:
            f = a.select_folder_finish(r).get_path()
        except:
            f = ""
        r = b.get_ancestor(Adw.EntryRow)
        if not r: return
        r.set_text(f)
        if r.get_show_apply_button(): r.emit("apply")

class VaultItem(ListItem):
    def __init__(self):
        super().__init__(child=Adw.PreferencesGroup())
        for i in ("cypherdir", "mountpoint"):
            r = LabelRow(title=getattr(Vault, i).nick or i.title())
            r.add_suffix(Button(name=i, icon_name="document-open", valign=Gtk.Align.CENTER, css_classes=["flat"], tooltip_text="Open Folder", callback=VaultItem.open_folder))
            setattr(self, i, r)
            self.get_child().add(r)
        b = Gtk.Box()
        b.append(Button(css_classes=["circular", "flat"], icon_name="document-edit", tooltip_text="Edit", callback=self.__class__.edit))
        self.do_button = Button(css_classes=["circular", "flat"], callback=self.__class__.do)
        self.do_button.bind_property("icon-name", self.do_button, "tooltip-text", DEFAULT_BIND, self.__class__.tooltip_bind)
        b.append(self.do_button)
        self.get_child().set_header_suffix(b)

    @staticmethod
    def do(b):
        self = b.get_ancestor(VaultItem)
        if not self or not self.item: return
        if self.item.is_locked: self.item.unlock()
        else: self.item.lock()

    @staticmethod
    def edit(b):
        self = b.get_ancestor(VaultItem)
        if not self or not self.item: return
        self.item.edit()

    @staticmethod
    def open_folder(b):
        r = b.get_ancestor(VaultItem)
        if not r or not r.item: return
        f = getattr(r.item, b.get_name(), None)
        if not (isinstance(f, str) and f): return
        AppChooser(options={"uri": uri_encode(f), "content_type": "inode/directory"})

    def bind(self):
        self.bindings.append(self.item.bind_property("name", self.get_child(), "title", DEFAULT_BIND, self.__class__.title_bind))
        self.bindings.append(self.item.bind_property("cypherdir", self.cypherdir, "label", DEFAULT_BIND))
        self.bindings.append(self.item.bind_property("mountpoint", self.mountpoint, "label", DEFAULT_BIND))
        self.bindings.append(self.item.bind_property("is-locked", self.do_button, "icon-name", DEFAULT_BIND, self.__class__.icon_bind))

    @staticmethod
    def icon_bind(b, v): return "padlock-" + ("closed" if v else "open") + "-symbolic"

    @staticmethod
    def tooltip_bind(b, v): return "Lock" if v and "open" in v else "Unlock"

    @staticmethod
    def title_bind(b, v): return v or "Unnamed"

class Vaults(Adw.Bin):
    pause = GObject.Property(type=bool, default=False)
    def __init__(self):
        global Vaults
        Vaults = self
        super().__init__()
        if Vault.gocryptfs:
            Vault.list = List(Vault, unique="cypherdir", list=App.default.data.read(table="Vaults", return_dict=True, force_tuple=True))
            status = Adw.StatusPage(title="No Vaults", icon_name="system-lock-screen-symbolic")
            Vault.list.bind_property("n-items", status, "visible", DEFAULT_BIND, invert_bool_bind)
            v = Gtk.ListView(model=Gtk.NoSelection(model=Vault.list), factory=VaultItem.factory)
            v.set_css_classes([])
            self.set_child(Gtk.Overlay(child=Gtk.ScrolledWindow(child=v)))
            self.get_child().add_overlay(status)
        else: self.set_child(Adw.StatusPage(icon_name="system-lock-screen-symbolic", title="Could not find gocryptfs"))
        self.pause = DataSetting["Vaults Pause"] or False
        self.connect("notify::pause", self.__class__.pause_changed)
        self.add_css_class("vaults")

    @staticmethod
    def pause_changed(self, p):
        DataSetting["Vaults Pause"] = self.pause
        if not self.pause and Vault.gocryptfs and hasattr(Vault, "list"):
            Vault.sync_all()
            for i in Vault.list:
                if i.is_locked and i.prompt_at_startup: i.unlock()

    def setup_header(self, header):
        header.pack_end(Button(icon_name="list-add", tooltip_text="Add", callback=Vault.new, sensitive=Vault.gocryptfs))
        header.pack_start(Button(t=Gtk.ToggleButton, css_classes=("flat",), tooltip_text="Pause", icon_name="media-playback-pause", bindings=[(self, "pause", None, "active", SYNC_BIND)]))

class Controllers(Gtk.Overlay):
    pause = GObject.Property(type=bool, default=False)
    def __init__(self):
        global Controllers
        Controllers = self
        status = Adw.StatusPage(title="No Controllers", icon_name="input-gaming-symbolic")
        Controller.list.bind_property("n-items", status, "visible", DEFAULT_BIND, invert_bool_bind)
        v = Gtk.ListView(model=Gtk.NoSelection(model=Controller.list), factory=ControllerItem.factory)
        v.set_css_classes([])
        super().__init__(child=Gtk.ScrolledWindow(child=v))
        self.add_overlay(status)
        self.add_css_class("controllers")
        self.connect("notify::pause", self.__class__.pause_changed)
        self.pause = DataSetting["Controllers Pause"] or False

    @staticmethod
    def pause_changed(self, p):
        DataSetting["Controllers Pause"] = self.pause
        if self.pause:
            if getattr(self, "monitor", None):
                self.monitor.cancel()
                del self.monitor
            for i in [i for i in Controller.list]: i.remove()
        else:
            try:
                previous = Spawner("pactl list short").output.split("\n")
                for i in previous:
                    if "sink_name=shell-ds4" in i:
                        _id = i.split("\t", 1)[0]
                        Spawner(f"pactl unload-module {_id}", detach=True)
            except: pass
            for i in list_dir("/dev"):
                if i.startswith("hidraw"): Task.invoke(self.__class__.try_hidraw, f"/dev/{i}")
            if not getattr(self, "monitor", None):
                self.monitor = Gio.File.new_for_path("/dev").monitor_directory(Gio.FileMonitorFlags.NONE)
                self.monitor.connect("changed", self.__class__.dev_changed)

    def setup_header(self, header): header.pack_start(Button(t=Gtk.ToggleButton, css_classes=("flat",), tooltip_text="Pause", icon_name="media-playback-pause", bindings=[(self, "pause", None, "active", SYNC_BIND)]))


    @staticmethod
    def try_hidraw(device):
        try:
            info = get_contents(f"/sys/class/hidraw/{device.split('/dev/', 1)[-1]}/device/uevent").decode()
            name = info.split("HID_NAME=", 1)[-1].split("\n", 1)[0]
            addr = info.split("HID_UNIQ=", 1)[-1].split("\n", 1)[0].upper()
        except: return
        if Controller.list[addr]: return
        if name in ("Wireless Controller",): Controller(device, addr, "bluetooth")
        elif name in ("Sony Computer Entertainment Wireless Controller", "Sony Interactive Entertainment Wireless Controller"): Controller(device, addr, "usb")

    @staticmethod
    def dev_changed(m, f, fo, t):
        path = f.get_path()
        name = basename(path)
        if name.startswith("hidraw"):
            if t == Gio.FileMonitorEvent.DELETED:
                for i in Controller.list:
                    if i.device == path: Task.invoke(i.remove)
            if t == Gio.FileMonitorEvent.CREATED: GLib.timeout_add(1000, Controllers.try_hidraw, path)

class Settings(Window):
    APPEARANCE = "org.freedesktop.appearance"
    DESKTOP = "org.gnome.desktop.interface"
    WM = "org.gnome.desktop.wm.preferences"

    user_avatar = GObject.Property(type=str)
    user_name = GObject.Property(type=str)

    font = GObject.Property(type=Pango.FontDescription)
    document_font = GObject.Property(type=Pango.FontDescription)
    monospace_font = GObject.Property(type=Pango.FontDescription)
    text_scaling_factor = GObject.Property(type=float, minimum=0.01, maximum=1000.00, default=1.00)

    accent_color = GObject.Property(type=RGBA)
    color_scheme = GObject.Property(type=Adw.ColorScheme, default=Adw.ColorScheme.FORCE_LIGHT)
    high_contrast = GObject.Property(type=bool, default=False)

    theme = GObject.Property(type=str)
    icon_theme = GObject.Property(type=str)
    button_layout = GObject.Property(type=str)

    reduced_motion = GObject.Property(type=bool, default=False)

    polkit_agent = GObject.Property(type=bool, default=True)
    player_agent = GObject.Property(type=bool, default=True)

    apps = GObject.Property(type=bool, default=True)
    wallpaper = GObject.Property(type=bool, default=True)
    background = GObject.Property(type=bool, default=True)
    wayland_client = GObject.Property(type=bool, default=True)
    virtual_keyboard = GObject.Property(type=bool, default=True)
    virtual_pointer = GObject.Property(type=bool, default=True)
    primary_selection = GObject.Property(type=bool, default=False)

    portals = GObject.Property(type=bool, default=True)

    disable_printing = GObject.Property(type=bool, default=True)
    disable_save_to_disk = GObject.Property(type=bool, default=False)
    disable_application_handlers = GObject.Property(type=bool, default=False)
    disable_location = GObject.Property(type=bool, default=True)
    disable_camera = GObject.Property(type=bool, default=True)
    disable_microphone = GObject.Property(type=bool, default=False)
    disable_sound_output = GObject.Property(type=bool, default=False)

    pages = {
        "User": {},
        "Appearance": {
            "Fonts": ["font", "document_font", "monospace_font", "text_scaling_factor"],
            "Colors": ["accent_color", "color_scheme", "high_contrast"],
            "Themes": ["theme", "icon_theme", "button_layout"],
            "Animations": ["reduced_motion"]
            },
        "Audio": {},
        "Controllers": {},
        "Clipboard": {},
        "Vaults": {},
        "Notifications": {},
        "Portal": {
            "Lockdown": ["disable_printing", "disable_save_to_disk", "disable_application_handlers", "disable_location", "disable_camera", "disable_microphone", "disable_sound_output"]
        },
        "Advanced": {
            "Agents": ["polkit_agent", "player_agent"],
            "Features": ["apps", "wallpaper", "background", "wayland_client"],
            "Input": ["virtual_keyboard", "virtual_pointer", "primary_selection"],
            }
        }

    def __init__(self):
        global Settings
        Settings = self
        stack = Adw.ViewStack()
        self.set_visible_child_name = stack.set_visible_child_name
        toolbar2 = Adw.ToolbarView(content=Adw.ViewSwitcherSidebar(stack=stack))
        header2 = Adw.HeaderBar()
        header2.pack_end(Button(t=Gtk.MenuButton, menu_model=App.default.default_menu, icon_name="open-menu", tooltip_text="Menu"))
        toolbar2.add_top_bar(header2)
        view = Adw.OverlaySplitView(content=Adw.NavigationPage(title="Content", child=stack), sidebar=Adw.NavigationPage(title="Settings", child=toolbar2))
        navigation = Adw.NavigationView()
        navigation.add(Adw.NavigationPage(title="Settings", child=view))
        super().__init__(content=navigation)
        self.stack = stack
        self.set_properties(default_width=800, default_height=800, hide_on_close=True)
        self.breakpoint = Adw.Breakpoint.new(Adw.BreakpointCondition.new_length(Adw.BreakpointConditionLengthType.MAX_WIDTH, 650, Adw.LengthUnit.PX))
        self.breakpoint.add_setter(view, "collapsed", True)
        self.add_breakpoint(self.breakpoint)
        for page, groups in self.__class__.pages.items():
            toolbar = Adw.ToolbarView()
            header = Adw.HeaderBar()
            toolbar.add_top_bar(header)
            header.pack_start(Button(t=Gtk.ToggleButton, icon_name="sidebar-show", tooltip_text="Sidebar", bindings=[(view, "show-sidebar", None, "active", SYNC_BIND)]))
            if page == "Vaults":
                l = [App.default.data_folder.get_path(), "/usr/bin", "/bin"]
                if FLATPAK_ID: l.extend(["/run/host/root/bin", "/run/host/root/usr/bin"])
                for i in l:
                    f = Path(i, "gocryptfs")
                    if exists(f):
                        Vault.gocryptfs = f
                        break
                p = Vaults()
                self.popout_button(p, header)
            elif page == "Audio":
                p = PipewireManager()
                self.popout_button(p, header)
            elif page == "Controllers":
                p = Controllers()
                self.popout_button(p, header)
            elif page == "Notifications":
                p = Notifications()
                self.popout_button(p, header)
            elif page == "Clipboard":
                p = Clipboard()
                self.popout_button(p, header)
            else:
                p = GroupsPage()
            toolbar.set_content(p)
            stack.add_titled(toolbar, page, page)
            if hasattr(p, "setup_header"): p.setup_header(header)
            if page == "Portal":
                s = Gtk.Switch()
                self.portals = DataSetting["Portals"] != False
                self.bind_property("portals", s, "active", SYNC_BIND)
                self.connect("notify::portals", self.__class__.do_changed)
                header.pack_end(s)
            if page == "User":
                self.avatar = Adw.Avatar(show_initials=True, size=192)
                o = Gtk.Overlay(child=self.avatar, halign=Gtk.Align.CENTER)
                o.add_overlay(Button(css_classes=["blur-background", "circular", "avatar-edit"], halign=Gtk.Align.END, valign=Gtk.Align.END, tooltip_text="Edit", icon_name="document-edit", callback=self.__class__.avatar_edit_prompt))
                p.add(o)
                g = Adw.PreferencesGroup()
                p.add(g)
                p.add(Adw.EntryRow(title="ID", text=GLib.getenv("USER"), sensitive=False))
                r = Adw.EntryRow(title="Name")
                self.user_avatar = DataSetting["User Avatar"] or ""
                self.user_name = DataSetting["User Name"] or ""
                self.connect("notify::user-avatar", self.__class__.do_changed)
                self.connect("notify::user-name", self.__class__.do_changed)
                self.bind_property("user-name", r, "text", SYNC_BIND)
                r.bind_property("text", self.avatar, "text", DEFAULT_BIND, self.__class__.user_avatar_bind)
                p.add(r)
                if self.user_avatar: PaintableTask(func=self.__class__.avatar_finish_func, uri=self.user_avatar)
            if page == "Advanced":
                if View and GLib.getenv("NIRI_CONFIG"):
                    r = Button(callback=self.__class__.do_niri_config, t=Adw.ButtonRow, title="Niri Config")
                    p.add(r)
                    p.get_group(0).set_title("Configs")
                if View and GLib.getenv("WAYFIRE_CONFIG_FILE"):
                    r = Button(callback=self.__class__.do_wayfire_config, t=Adw.ButtonRow, title="Wayfire Config")
                    p.add(r)
                    p.get_group(0).set_title("Configs")
            for k, v in (groups.items() if groups else {}):
                g = Adw.PreferencesGroup(title=k)
                p.add(g)
                for i in v:
                    if not self.find_property(i): continue
                    prop = getattr(self.__class__, i)
                    t = prop.type.name
                    title = prop.nick or i.replace("_", " ").title()
                    if t == "GdkRGBA":
                        if i == "accent_color":
                            self.accent_color = RGBA(s=DataSetting[title] or "#3584e4")
                            self.bind_property(i, Gtk.Settings.get_default(), "gtk-accent-color", DEFAULT_BIND)
                            self.bind_property(i, CSS(priority=Gtk.STYLE_PROVIDER_PRIORITY_USER), "css", DEFAULT_BIND, self.__class__.accent_bind)
                        r = ColorRow()
                        self.bind_property(i, r, "rgba", SYNC_BIND)
                    elif t == "AdwColorScheme" and i == "color_scheme":
                        self.color_scheme = Adw.ColorScheme.FORCE_DARK if DataSetting[title] == "Dark" else Adw.ColorScheme.FORCE_LIGHT
                        self.bind_property(i, App.default.get_style_manager(), "color-scheme", DEFAULT_BIND)
                        r = ToggleGroupRow(toggles=[Adw.Toggle(label=i, name=i, icon_name=ii + "-symbolic") for i, ii in (("Light", "weather-clear"), ("Dark", "weather-clear-night"),)])
                        self.bind_property(i, r, "active", SYNC_BIND, self.__class__.color_bind, self.__class__.color_bind)
                    elif t == "PangoFontDescription":
                        if i == "font":
                            self.font = Pango.FontDescription.from_string(DataSetting[title] or "Adwaita Sans 11")
                            self.bind_property(i, Gtk.Settings.get_default(), "gtk-font-name", DEFAULT_BIND, font_bind)
                        if i == "document_font":
                            self.document_font = Pango.FontDescription.from_string(DataSetting[title] or "Adwaita Sans 12")
                        if i == "monospace_font":
                            self.monospace_font = Pango.FontDescription.from_string(DataSetting[title] or "Adwaita Mono 11")
                        r = FontRow(button_kwargs={"use_font": True})
                        self.bind_property(i, r, "font_desc", SYNC_BIND)
                    elif t == "gchararray":
                        if i == "theme":
                            self.theme = DataSetting[title] or "Adwaita-empty"
                            self.bind_property(i, Gtk.Settings.get_default(), "gtk-theme-name", DEFAULT_BIND)
                        if i == "button_layout":
                            v = DataSetting[title]
                            self.button_layout = v if v != None else ":close"
                            self.bind_property(i, Gtk.Settings.get_default(), "gtk-decoration-layout", DEFAULT_BIND)
                        if i == "icon_theme":
                            self.icon_theme = DataSetting[title] or "Adwaita"
                            self.bind_property(i, Gtk.Settings.get_default(), "gtk-icon-theme-name", DEFAULT_BIND)
                        r = Adw.EntryRow()
                        self.bind_property(i, r, "text", SYNC_BIND)
                    elif t == "gdouble":
                        if i == "text_scaling_factor":
                            v = DataSetting[title]
                            self.text_scaling_factor = float(v if v != None else 1.0)
                        n = len(str(prop.minimum)) - 2
                        step = 10 ** -(n)
                        r = Adw.SpinRow.new_with_range(prop.minimum, prop.maximum, float(f"{step:.{n}f}"))
                        r.set_digits(n)
                        self.bind_property(i, r, "value", SYNC_BIND)
                    elif t == "gboolean":
                        v = DataSetting[title]
                        setattr(self, i, v if v != None else prop.default)
                        if i == "reduced_motion": self.bind_property(i, Gtk.Settings.get_default(), "gtk-interface-reduced-motion", DEFAULT_BIND)
                        if i == "high_contrast":
                            self.bind_property(i, Gtk.Settings.get_default(), "gtk-interface-contrast", DEFAULT_BIND, self.__class__.contrast_bind)
                            adw.adw_settings_start_override(adw_settings)
                            adw.adw_settings_override_high_contrast(adw_settings, bool(v))
                        if i == "primary_selection": self.bind_property(i, Gtk.Settings.get_default(), "gtk-enable-primary-paste", DEFAULT_BIND)
                        r = Adw.SwitchRow()
                        self.bind_property(i, r, "active", SYNC_BIND)
                    else: continue
                    r.set_title(title)
                    p.add(r)
                    self.connect(f"notify::{i.replace('_', '-')}", self.__class__.do_changed)
            if page == "Portal":
                g = Adw.PreferencesGroup(title="Permissions")
                g.add(Button(t=Adw.ButtonRow, title="Clear Stored Permissions", callback=Permission.clear))
                p.add(g)
        stack.bind_property("visible-child-name", view.get_content(), "title", DEFAULT_BIND)

    @staticmethod
    def accent_bind(b, v):
        v = v.to_string()
        return f":root {{ --accent-color-bg: {v}; --accent-color-fg: {v}; --accent-color: {v}; --accent-blue: {v}; }}"

    def popout_button(self, content, header):
        toolbar = header.get_ancestor(Adw.ToolbarView)
        toolbar.content = content
        header.pack_end(Button(callback=self.__class__.do_popout_button, bindings=[(content, "root", None, "icon-name", DEFAULT_BIND, self.__class__.popout_button_icon_bind), (None, "icon-name", None, "tooltip-text", DEFAULT_BIND, self.__class__.popout_button_tooltip_bind)]))

    @staticmethod
    def do_popout_button(b):
        stack = b.get_ancestor(Adw.ViewStack)
        Settings.toggle_popout(stack.get_visible_child_name() if stack else b.get_root().get_name())

    def toggle_popout(self, page):
        page_toolbar = self.stack.get_child_by_name(page)
        content = page_toolbar.content
        page_content = page_toolbar.get_content()
        page_toolbar.set_content(None)
        page_content.unparent()
        root = content.get_root()
        content.unparent()
        page_toolbar.set_content(None)
        if isinstance(page_content, Adw.StatusPage):
            Task.invoke(page_toolbar.set_content, content)
            if root:
                root.set_content(None)
                root.close()
        else:
            page_toolbar.set_content(Adw.StatusPage(title=f"{page} is open in another window"))
            toolbar = Adw.ToolbarView(content=content)
            header = Adw.HeaderBar()
            toolbar.add_top_bar(header)
            Settings.popout_button(content, header)
            w = Adw.ApplicationWindow(default_width=600, default_height=600, application=App.default, title=page, name=page, content=Adw.ToastOverlay(child=toolbar))
            if hasattr(content, "setup_header"): content.setup_header(header)
            w.connect("close-request", self.__class__.do_close_popout_window)
            w.present()

    @staticmethod
    def do_close_popout_window(w):
        if not w.get_content(): return
        w.set_content(None)
        Task.invoke(Settings.toggle_popout, w.get_name())

    @staticmethod
    def popout_button_tooltip_bind(b, v): return "Pop Out" if v == "adw-external-link-symbolic" else "Back to Settings"

    @staticmethod
    def popout_button_icon_bind(b, v): return "adw-external-link-symbolic" if v == Settings else "edit-undo-symbolic"

    @staticmethod
    def do_popout(b):
        w = b.get_ancestor(Adw.ToolbarView)
        view = b.get_ancestor(Adw.NavigationView)
        page = view.get_visible_page()
        page.set_child(None)
        view.pop()
        b.unparent()
        w.unparent()
        Adw.Window(content=w, title=page.get_title(), default_width=Settings.get_property("default-width"), default_height=Settings.get_property("default-height")).present()

    @staticmethod
    def view_page(title, path):
        toolbar = Adw.ToolbarView(content=View(uri_encode(path)))
        header = Adw.HeaderBar()
        header.pack_end(Button(callback=Settings.__class__.do_popout, icon_name="adw-external-link", tooltip_text="Pop Out"))
        toolbar.add_top_bar(header)
        page = Adw.NavigationPage(title=title, child=toolbar)
        Settings.get_content().push(page)

    @staticmethod
    def do_wayfire_config(b): Settings.view_page(b.get_title(), GLib.getenv("WAYFIRE_CONFIG_FILE"))

    @staticmethod
    def do_niri_config(b): Settings.view_page(b.get_title(), GLib.getenv("NIRI_CONFIG"))

    @staticmethod
    def avatar_finish_func(p): Settings.avatar.set_custom_image(p)

    @staticmethod
    def set_avatar(p):
        Settings.user_avatar = p.get_extra_child().get_row(0).get_text()

    @staticmethod
    def avatar_edit_prompt(b):
        r = URIRow(multiple=False, text=Settings.user_avatar)
        g = Adw.PreferencesGroup()
        g.add(r)
        p = Prompt(heading="Avatar URI", callback=Settings.__class__.set_avatar, extra_child=g)
        p.present(Settings)

    @staticmethod
    def user_avatar_bind(b, v): return v or GLib.getenv("USER")

    @staticmethod
    def contrast_bind(b, v): return Gtk.InterfaceContrast.MORE if v else Gtk.InterfaceContrast.NO_PREFERENCE

    @staticmethod
    def color_bind(b, v): return ("Light" if v == Adw.ColorScheme.FORCE_LIGHT else "Dark") if isinstance(v, int) else (Adw.ColorScheme.FORCE_LIGHT if v == "Light" else Adw.ColorScheme.FORCE_DARK)

    @staticmethod
    def do():
        if Settings.get_mapped(): Settings.set_visible(False)
        else: Settings.present()

    @staticmethod
    def to_name(p):
        p = p.replace("-", "_")
        if p == "contrast":
            p = "high_contrast"
        if p == "document_font_name":
            p = "document_font"
        if p == "monospace_font_name":
            p = "monospace_font"
        if p in ("font_name", "gtk_font_name"):
            p = "font"
        if p == "gtk_theme_name":
            p = "theme"
        if p == "gtk_icon_theme_name":
            p = "icon_theme"
        if p == "gtk_decoration_layout":
            p = "button_layout"
        if p == "gtk_enable_primary_paste":
            p = "primary_selection"
        return p

    @staticmethod
    def name_to_portal(name=""):
        namespace = ""
        if name in ("button_layout"):
            namespace = Settings.WM
        if name in ("primary_selection", "theme", "icon_theme", "text_scaling_factor"):
            namespace = Settings.DESKTOP
        if name in ("reduced_motion", "high_contrast", "contrast", "accent_color", "color_scheme", "font", "document_font", "monospace_font"):
            namespace = Settings.APPEARANCE
        if name == "primary_selection":
            name = "gtk-enable-primary-paste"
        if name == "theme":
            name = "gtk-theme"
        if name == "high_contrast":
            name = "contrast"
        if name in ("font", "document_font", "monospace_font"):
            name += "-name"
        return (namespace, name.replace("_", "-"))

    @staticmethod
    def do_changed(self, p, get=False):
        name = Settings.to_name(p if isinstance(p, str) else (p.get_name()).lower().replace("-", "_").replace(" ", "_"))
        prop = getattr(self.__class__, name, None)
        if not prop: return
        namespace, get_name = Settings.name_to_portal(name)
        if get and not namespace: return
        title = prop.nick or name.replace("_", " ").title()
        v = getattr(self, name, None)
        value = None
        if isinstance(v, Gdk.RGBA):
            if not get and name == "accent_color":
                DataSetting[title] = Palette.get_hex(v)
            value = GLib.Variant.new_tuple(*tuple(GLib.Variant("d", i) for i in RGBA.rgb(v, True)))
        if isinstance(v, Pango.FontDescription):
            v = v.to_string()
        if type(v) == str:
            if not get:
                DataSetting[title] = v
            value = get_variant(v)
        if type(v) == bool:
            if not get:
                DataSetting[title] = v
            if name in ("high_contrast", "reduced_motion"):
                value = GLib.Variant.new_uint32(int(v))
            else:
                value = get_variant(v)
        if type(v) == float:
            if not get:
                DataSetting[title] = v
            value = get_variant(self.text_scaling_factor)
        if name == "color_scheme":
            if not get:
                DataSetting[title] = "Light" if v == Adw.ColorScheme.FORCE_LIGHT else "Dark"
            value = GLib.Variant.new_uint32(1 if v == Adw.ColorScheme.FORCE_DARK else 2 if v == Adw.ColorScheme.FORCE_LIGHT else 0)
        if get: return (namespace, get_name, value)
        if name == "apps": return Apps.sync()
        if name == "portals": return Portal.sync()
        if name == "player_agent": return Player.sync()
        if name == "virtual_keyboard": return Keyboard.sync()
        if name == "virtual_pointer": return Pointer.sync()
        if name == "polkit_agent": return Authorize.sync()
        if name == "background": return Background.sync()
        if name == "wallpaper": return Wallpaper.sync()
        if name == "high_contrast":
            adw.adw_settings_start_override(adw_settings)
            adw.adw_settings_override_high_contrast(adw_settings, bool(v))
        if name.startswith("disable-"): Portal.dbus.connection.emit_signal(None, PORTAL_PATH, "org.freedesktop.DBus.Properties", "PropertiesChanged", GLib.Variant("(sa{sv}as)", (f"{PT_ID}.Lockdown", {name: value}, tuple())))
        if name == "user-avatar":
            if self.user_avatar: PaintableTask(func=self.__class__.avatar_finish_func, uri=self.user_avatar)
            else: self.avatar.set_custom_image(None)
        if namespace == self.APPEARANCE and getattr(Niri, "connection", None): Niri.request("Action", { "DoScreenTransition": {} })
        if namespace: Portal.dbus.connection.emit_signal(None, PORTAL_PATH, f"{PT_ID}.Settings", "SettingChanged", GLib.Variant("(ssv)", (namespace, get_name, value)))

class Authorize(EntryPrompt):
    cookie = GObject.Property(type=str)
    invocation = GObject.Property(type=Gio.DBusMethodInvocation)

    def __init__(self, invocation, args):
        super().__init__(callback=self.__class__.do, confirm_callback=False, password=True)
        self.invocation = invocation
        action_id, message, icon_name, details, self.cookie, identities = args
        self.set_heading(message)
        self.present()

    @classmethod
    def sync(cls):
        AU_ID = "org.freedesktop.PolicyKit1"
        if not getattr(cls, "dbus", None) and SYSTEM:
            AUTHENTICATION_DBUS = {
                f"{AU_ID}.AuthenticationAgent": {
                    "methods": {
                      "BeginAuthentication": { "action_id": { "direction": "in", "type": "s" }, "message": { "direction": "in", "type": "s" }, "icon_name": { "direction": "in", "type": "s" }, "details": { "direction": "in", "type": "a{ss}" }, "cookie": { "direction": "in", "type": "s" }, "identities": { "direction": "in", "type": "a(sa{sv})" } },
                      "CancelAuthentication": { "cookie": { "direction": "in", "type": "s" }, },
            },}}
            try:
                cls.dbus = DBUS(AUTHENTICATION_DBUS, None, DBUS.path(tuple(AUTHENTICATION_DBUS.keys())[0]), Authorize.handle_dbus, connection=SYSTEM)
            except Exception as e: print("Polkit:", e)
        if getattr(cls, "dbus", None):
            proxy = Gio.DBusProxy.new_sync(cls.dbus.connection, Gio.DBusProxyFlags.NONE, None, AU_ID, DBUS.path(AU_ID) + "/Authority", f"{AU_ID}.Authority", None)
            if Settings.polkit_agent: proxy.call_sync("RegisterAuthenticationAgent", GLib.Variant("((sa{sv})ss)", (("unix-session", {"session-id": GLib.Variant("s", GLib.getenv("XDG_SESSION_ID"))}), GLib.get_language_names()[0], cls.dbus.path)), Gio.DBusCallFlags.ALLOW_INTERACTIVE_AUTHORIZATION, GLib.MAXINT, None)
            else:
                try: proxy.call_sync("UnregisterAuthenticationAgent", GLib.Variant("((sa{sv})s)", (("unix-session", {"session-id": GLib.Variant("s", GLib.getenv("XDG_SESSION_ID"))}), cls.dbus.path)), Gio.DBusCallFlags.ALLOW_INTERACTIVE_AUTHORIZATION, GLib.MAXINT, None)
                except: pass

    @staticmethod
    def do(self, r):
        if r == "cancel" or not self.invocation: return self.finish()
        def r(spawner, text):
            if not self.invocation: return True
            if "SUCCESS" in text:
                self.finish()
                return True
            elif "FAILURE" in text:
                self.get_extra_child().set_text("")
                self.get_extra_child().set_property("placeholder-text", "Try Again...")
                window = self.get_ancestor(Gtk.Window)
                if window:
                    window.set_child(None)
                    window.close()
                self.present()
            else: spawner.write(self.get_extra_child().get_text().encode())
        Spawner(["/usr/lib/polkit-1/polkit-agent-helper-1", GLib.getenv("USER"), self.cookie], r)

    def finish(self):
        if self.invocation: self.invocation.return_value(None)
        self.invocation = None

    @staticmethod
    def handle_dbus(dbus=None, connection=None, sender=None, path=None, i="", m="", p=None, inv=None):
        if m == "BeginAuthentication": return Authorize(inv, p)
        if m == "CancelAuthentication":
            for it in Gtk.Window.get_toplevels():
                if isinstance(it.get_child(), Authorize) and it.get_child().cookie == p[0]: it.get_child().close()

class CancellablePrompt(Prompt):
    handle = GObject.Property(type=str)
    def __init__(self, *args, handle="", **kwargs):
        super().__init__(*args, **kwargs, confirm_callback=False, callback=self.__class__.try_do)
        self.handle = handle
        if self.handle: Request.export(self.handle, self.close)

    @staticmethod
    def try_do(self, r):
        try: self.do(r)
        except Exception as e: print("CancellablePrompt:", e)
        if self.handle: Request.remove(self.handle)

class ScreenCast(CancellablePrompt):
    niri_sessions = {}
    sessions = {}
    session = GObject.Property(type=str)
    session_handle = GObject.Property(type=str)
    video_selected = GObject.Property(type=str)
    audio_selected = GObject.Property(type=int)
    file = GObject.Property(type=Gio.File)
    show_cursor = GObject.Property(type=bool, default=True)
    invocation = GObject.Property(type=Gio.DBusMethodInvocation)
    options = GObject.Property(type=object)
    iface = "org.gnome.Mutter.ScreenCast"

    def __init__(self, inv=None, p=None, audio_select=False):
        super().__init__(handle=p[0] if p else "")
        self.session_handle = p[1] if p else ""
        self.invocation = inv
        self.videos = {}
        box = Gtk.ListBox(css_classes=("boxed-list", "main"), selection_mode=Gtk.SelectionMode.NONE)
        self.set_properties(heading="Start Share" if self.invocation else "Start Recording", extra_child=box)
        if not self.invocation:
            self.videos["None"] = False
        toplevels = getattr(ImageCopy, "toplevel_capture", False)
        if getattr(ImageCopy, "manager", None):
            for i in Gdk.Display.get_default().get_monitors():
                self.videos[i.get_connector()] = i
            self.videos["Select Area"] = "Select Area"
        if self.invocation and p and getattr(self.__class__, "iface", None) and getattr(Niri, "connection", None):
            self.session = self.__class__.niri_sessions[p[1]]
            self.videos["niri Dynamic Cast Target"] = 1
            toplevels = True
        if toplevels and ImageCopy.toplevel_list.name.decode() in Wayland.interfaces:
            o = Wayland.bind(ImageCopy.toplevel_list)
            if o:
                o.screencast = self
                o.dispatcher(ImageCopy.toplevel_list_dispatcher)
                Gdk.Display.get_default().sync()
                o.stop()
        if not self.videos:
            self.invocation.return_value(GLib.Variant("(ua{sv})", (1, {}))) if self.invocation else None
            return
        select = Adw.ComboRow(title="Video Source", model=Gtk.StringList.new(tuple(self.videos.keys())))
        box = self.get_extra_child()
        box.append(select)
        if audio_select:
            s = Adw.ComboRow(title="Audio Source", model=PipewireNode.recordable_options)
            s.bind_property("selected", self, "audio-selected", DEFAULT_BIND)
            box.append(s)
        r = Adw.SwitchRow(title="Show Cursor", active=True)
        r.bind_property("active", self, "show-cursor", DEFAULT_BIND)
        box.append(r)
        if not self.invocation:
            select.bind_property("selected", r, "visible", DEFAULT_BIND, bool_bind)
            r = Adw.ActionRow(title="Save Location")
            b = Button(callback=self.__class__.select_file, icon_name="folder-open", valign=Gtk.Align.CENTER, bindings=[(self, "file", None, "tooltip-text", None, self.__class__.file_bind)])
            r.add_suffix(b)
            box.append(r)
        select.bind_property("selected-item", self, "video-selected", DEFAULT_BIND, string_bind)
        self.present()

    @staticmethod
    def file_bind(b, v): return v.get_uri() if v else "Select File"

    def get_filename(self): return f"{GLib.DateTime.new_now_local().format('%Y%m%d%H%M%S')}.mp4"

    @staticmethod
    def select_file(b):
        self = b.get_ancestor(ScreenCast)
        if not self: return
        Gtk.FileDialog(initial_name=self.get_filename()).save(self.get_root(), None, self.__class__.do_select_file, self)

    @staticmethod
    def do_select_file(d, r, self):
        try:
            self.file = d.save_finish(r)
        except:
            self.file = None

    @staticmethod
    def stop_recording(d):
        if getattr(d, "pipeline", None):
            pipeline = d.pipeline
            del d.pipeline
            p = pipeline.get_by_name("PipeWire")
            if p: p.send_event(Gst.Event.new_eos())
            if getattr(pipeline, "source", False): pipeline.source.emit("end-of-stream")
            bus = pipeline.get_bus()
            bus.add_signal_watch()
            bus.connect("message", ScreenCast.do_finish, pipeline)
            pipeline.send_event(Gst.Event.new_eos())
        if getattr(d, "pid", None): Spawner(f"pkill -SIGINT -p {d.pid}")

    @staticmethod
    def do_finish(bus, message, pipeline):
        if message.type == Gst.MessageType.ERROR or message.type == Gst.MessageType.EOS: Task.invoke(pipeline.set_state, Gst.State.NULL)

    @staticmethod
    def do_pick(arg, self):
        if arg == False: self.__class__.do(self, "cancel")
        else: self.__class__.do(self, "confirm", tuple(arg))

    def do(self, c, result=False):
        if c != "confirm":
            if self.invocation: self.invocation.return_value(GLib.Variant("(ua{sv})", (1, {})))
            return
        vs = self.videos[self.video_selected]
        if vs == "Select Area" and not result:
            Selector(function_data=self, function=self.__class__.do_pick)
            return
        if not self.invocation:
            if self.video_selected == "None" and self.videos["None"] == False and not self.audio_selected: return
            plaunch = ""
            video = audio = False
            if vs:
                if result:
                    video, x, y, w, h = result
                else:
                    video, x, y, w, h = vs, -1, -1, 0, 0
                if isinstance(video, Gdk.Monitor):
                    g = video.get_geometry()
                    crop = ImageCopy.get_crop(W=g.width, H=g.height, w=w, h=h, x=x, y=y)
                    plaunch += f" appsrc emit-signals=false format=time do-timestamp=true is-live=true max-buffers=4 block=false name=Source !{crop} vapostproc ! vah264enc ! h264parse ! queue ! Mux."
            if self.audio_selected:
                audio = PipewireNode.recordable.get_item(self.audio_selected - 1).props["object.serial"]
                plaunch += " pipewiresrc name=PipeWire do-timestamp=true provide-clock=false ! queue max-size-time=500000000 ! audioconvert ! audioresample ! audio/x-raw,rate=48000,channels=2 ! opusenc bitrate-type=cbr bitrate=128000 frame-size=20 ! queue ! Mux."
            if not (audio or video): return
            p = Prompt(heading="Stop Recording", callback=self.__class__.stop_recording)
            p.remove_response("cancel")
            plaunch = plaunch.strip() + f" mp4mux name=Mux ! filesink name=File"
            pipeline = p.pipeline = Gst.parse_launch(plaunch.strip())
            pipeline.get_by_name("File").set_property("location", self.file.get_uri() if self.file else self.get_filename())
            if audio: pipeline.get_by_name("PipeWire").set_property("target-object", audio)
            if video:
                pipeline.source = pipeline.get_by_name("Source")
                pipeline.args = {"source": video, "cursor": self.show_cursor}
                frame = ImageCopy.capture_frame(**pipeline.args)
                if not frame: return
                frame.prompt = p
                frame.do_ready = self.__class__.recording_do_ready
                pipeline.set_state(Gst.State.PLAYING)
            else: pipeline.set_state(Gst.State.PLAYING)
            p.present()
        elif not isinstance(vs, Gdk.Monitor) and not result and self.session and getattr(Niri, "connection", None) and SESSION:
            b = Gio.DBusProxy.new_sync(SESSION, Gio.DBusProxyFlags.NONE, None, self.__class__.iface, self.session, self.__class__.iface + ".Session", None)
            SESSION.signal_subscribe(None, self.__class__.iface + ".Stream", "PipeWireStreamAdded", b.call_sync("RecordWindow", GLib.Variant("(a{sv})", ({"window-id": GLib.Variant("t", int(vs.identifier)), "cursor-mode": GLib.Variant("u", int(self.show_cursor))}, )), Gio.DBusCallFlags.NONE, 5000, None)[0], None, Gio.DBusSignalFlags.NONE, self.__class__.stream_added, self)
            b.call_sync("Start", None, Gio.DBusCallFlags.NONE, 5000, None)
        else:
            vs = result or vs
            for k, v in ScreenCast.sessions.items():
                if v["Video Source"] == vs and v["Show Cursor"] == self.show_cursor:
                    ScreenCast.sessions[k]["Invocations"].append(self.invocation)
                    ScreenCast.sessions[k]["Handles"].append(self.session_handle)
                    return
            n = str(len(tuple(ScreenCast.sessions.keys())))
            ScreenCast.sessions[n] = {
                "Invocations": [self.invocation],
                "Handles": [self.session_handle],
                "Video Source": vs,
                "Show Cursor": self.show_cursor
            }
            a = vs if isinstance(vs, tuple) else False
            ScreenCast.sessions[n]["Args"] = args = {"source": a[0] if a else vs, "x": a[1] if a else -1, "y": a[2] if a else -1, "w": a[3] if a else 0, "h": a[4] if a else 0, "cursor": self.show_cursor}
            frame = ImageCopy.capture_frame(source=args["source"], cursor=args["cursor"])
            if not frame: return
            frame.session, frame.do_ready = n, self.__class__.share_do_ready

    @staticmethod
    def recording_do_ready(proxy, buffer):
        if not hasattr(proxy, "prompt"): return
        if not hasattr(proxy.prompt, "pipeline"):
            del proxy.prompt
            return
        pipeline = proxy.prompt.pipeline
        pipeline.source.emit("push-sample", Gst.Sample.new(buffer, ImageCopy.get_caps(buffer), None, None))
        ImageCopy.new_frame(proxy, **pipeline.args)

    @staticmethod
    def share_do_ready(proxy, buffer):
        if not hasattr(proxy, "session"): return
        if not proxy.session in ScreenCast.sessions:
            Task.invoke(ImageCopy.destroy_object, proxy)
            return
        args = ScreenCast.sessions[proxy.session]["Args"]
        if not ScreenCast.sessions[proxy.session].get("Pipeline", False):
            crop = ImageCopy.get_crop(W=proxy.width, H=proxy.height, w=args["w"], h=args["h"], x=args["x"], y=args["y"])
            p = f"appsrc emit-signals=false format=time do-timestamp=true is-live=true block=false name=Source !{crop} vapostproc ! pipewiresink name=PipeWire client_name=shell-screencast-{proxy.session} mode=2"
            ScreenCast.sessions[proxy.session]["Pipeline"] = pipeline = Gst.parse_launch(p)
            pipeline.pipewire, pipeline.source = [pipeline.get_by_name(i) for i in ("PipeWire", "Source")]
            pipeline.set_bus(None)
            pipeline.set_properties(async_handling=False, message_forward=False)
            pipeline.set_state(Gst.State.PLAYING)
        pipeline = ScreenCast.sessions[proxy.session]["Pipeline"]
        pipeline.source.emit("push-sample", Gst.Sample.new(buffer, ImageCopy.get_caps(buffer), None, None))
        for i in [i for i in ScreenCast.sessions[proxy.session]["Invocations"]]:
            if not "Node ID" in ScreenCast.sessions[proxy.session]: continue
            i.return_value(GLib.Variant("(ua{sv})", (0, { "streams": GLib.Variant("a(ua{sv})", [(ScreenCast.sessions[proxy.session]["Node ID"], {"position": GLib.Variant("(ii)", (0, 0)), "size": GLib.Variant("(ii)", (1000, 1000)), "source_type": GLib.Variant("u", 1)}), ]), "persist_mode": GLib.Variant("u", 0), "pipewire-serial": GLib.Variant("t", ScreenCast.sessions[proxy.session]["Object ID"] )})))
            ScreenCast.sessions[proxy.session]["Invocations"].remove(i)
        ImageCopy.new_frame(proxy, source=args["source"], cursor=args["cursor"])

    @staticmethod
    def stream_added(conn, sender, signal, path, iface, params, self): self.invocation.return_value(GLib.Variant("(ua{sv})", (0, { "streams": GLib.Variant("a(ua{sv})", [(params[0], {"size": GLib.Variant("(ii)", (1, 1)), "source_type": GLib.Variant("u", 2)}), ]), "persist_mode": GLib.Variant("u", 0), })))

class AccessDialog(CancellablePrompt):
    invocation = GObject.Property(type=Gio.DBusMethodInvocation)
    def __init__(self, inv, handle, app_id, parent_window, title, subtitle, body, options):
        super().__init__(handle=handle, responses=(options.get("deny_label", "cancel"), options.get("grant_label", "confirm")), heading=title, body=f"{subtitle}\n{body}".strip() if body or subtitle else None)
        self.invocation = inv
        self.present()

    def do(self, r):
        if not self.invocation: return
        if r == self.responses[0]: self.invocation.return_value(GLib.Variant("(ua{sv})", (1, {})))
        else: self.invocation.return_value(GLib.Variant("(ua{sv})", (0, {})))
        self.invocation = None

class AccountPrompt(CancellablePrompt):
    invocation = GObject.Property(type=Gio.DBusMethodInvocation)
    def __init__(self, inv, handle="", app_id="", window="", options=None, reason=""):
        if options:
            reason = reason or options.get("reason", "")
        reason = f"{app_id or 'unspecified'} asks for your account's ID, name and avatar\n{reason or '... no reason'}".strip("\n").strip()
        super().__init__(handle=handle, heading="Account Information Request", body=reason, responses=("deny", "share"))
        self.invocation = inv
        self.present()

    def do(self, r):
        if not self.invocation: return
        if r == self.responses[0]: self.invocation.return_value(GLib.Variant("(ua{sv})", (1, {})))
        else: self.invocation.return_value(GLib.Variant("(ua{sv})", (0, {"id": get_variant(GLib.getenv("USER") or "user"), "name": get_variant(Settings.user_name or GLib.getenv("USER") or "user"), "image": get_variant(Settings.user_avatar)})))
        self.invocation = None

class PrepareInstallPrompt(CancellablePrompt):
    invocation = GObject.Property(type=Gio.DBusMethodInvocation)
    original_icon = GObject.Property(type=object)
    install_icon = GObject.Property(type=object)
    install_name = GObject.Property(type=str)
    def __init__(self, inv, handle, app_id, parent_window, name, icon, options):
        modal = options.get("modal", False)
        launcher_type = options.get("launcher_type", 1)
        launcher_type = "Application" if launcher_type == 1 else "WebApp" if launcher_type == 2 else "Unknown"
        target = options.get("target", "")
        editable_name = options.get("editable_name", True)
        editable_icon = options.get("editable_icon", False)
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        super().__init__(extra_child=box, handle=handle, heading=f"Install {launcher_type}" + (f"\n({target})" if target else ""))
        self.add_css_class("prepare-install")
        image = Gtk.Image(pixel_size=192)
        self.bind_property("install_icon", image, "name", DEFAULT_BIND, self.__class__.set_icon)
        try:
            self.install_icon = GLib.Variant("(sv)", (icon[0], GLib.Variant("ay", icon[1])))
        except Exception as e:
            self.install_icon = Gio.Icon.new_for_string("image-missing-symbolic").serialize()
        self.original_icon = self.install_icon
        box.append(image)
        if editable_icon or editable_name: box.append(Adw.PreferencesGroup())
        if editable_name:
            r = Adw.EntryRow(title="Name")
            self.bind_property("install-name", r, "text", SYNC_BIND)
            box.get_last_child().add(r)
        if editable_icon: box.get_last_child().add(Button(t=Adw.ButtonRow, title="Change Icon", callback=self.__class__.change_icon))
        self.install_name = name
        self.invocation = inv
        self.present()

    @staticmethod
    def change_icon(b):
        self = b.get_ancestor(PrepareInstallPrompt)
        if not self: return
        Gtk.FileDialog().open(self.get_root(), None, self.__class__.do_change_icon, self)

    @staticmethod
    def do_change_icon(a, r, self):
        try:
            f = a.open_finish(r)
            self.install_icon = GLib.Variant("(sv)", ("bytes", GLib.Variant("ay", get_contents(f))))
        except:
            self.install_icon = self.original_icon

    @staticmethod
    def set_icon(b, v):
        image = b.get_property("target")
        try: image.set_from_gicon(Gio.BytesIcon.deserialize(v))
        except: image.set_from_icon_name("image-missing-symbolic")

    def do(self, r):
        if not self.invocation: return
        if r == self.responses[0]: self.invocation.return_value(GLib.Variant("(ua{sv})", (1, {})))
        else: self.invocation.return_value(GLib.Variant("(ua{sv})", (0, {"name": get_variant(self.install_name), "icon": GLib.Variant("v", self.install_icon)})))
        self.install_icon = self.invocation = None
        self.install_name = ""

class UsbPrompt(CancellablePrompt):
    invocation = GObject.Property(type=Gio.DBusMethodInvocation)
    def __init__(self, inv, handle, parent_window, app_id, devices, options):
        heading = app_id or "Unknown App"
        heading += " wants access to the following USB devices:"
        group = Adw.PreferencesGroup()
        for i in devices:
            device_id, properties, access = i
            props = properties.get("properties", {})
            vendor = props.get("ID_VENDOR_FROM_DATABASE")
            model = props.get("ID_MODEL_FROM_DATABASE") or props.get("ID_MODEL_ENC")
            vendor_id = props.get("ID_VENDOR_ID", "0000")
            model_id = props.get("ID_MODEL_ID", "0000")
            name = " ".join(filter(None, [vendor, model]))
            r = LabelRow(title=name or "USB Device", label=f"({vendor_id}:{model_id})")
            group.add(r)
        super().__init__(extra_child=group, handle=handle, heading=heading)
        self.invocation = inv
        self.present()

    def do(self, r):
        if not self.invocation: return
        if r == self.responses[0]: self.invocation.return_value(GLib.Variant("(ua{sv})", (1, {})))
        else: self.invocation.return_value(GLib.Variant("(ua{sv})", (0, {})))

class BackgroundPrompt(CancellablePrompt):
    invocation = GObject.Property(type=Gio.DBusMethodInvocation)
    app = GObject.Property(type=str)
    def __init__(self, inv, handle, app_id, name):
        icon = None
        id = app_id
        if app_id and app_id + ".desktop" in DesktopApp.list.get_model():
            i = DesktopApp.list.get_model()[app_id + ".desktop"]
            app_id = i.name or app_id
            icon = Gtk.Image(overflow=Gtk.Overflow.HIDDEN, pixel_size=128)
            i.do_icon(icon)
        heading = app_id or "Unknown App"
        heading += " wants to run in the background"
        super().__init__(prefer_wide_layout=True, extra_child=icon, responses=["deny", "allow", "allow once"], handle=handle, heading=heading, default_response="allow once")
        if id:
            self.app = id
        self.invocation = inv
        self.present()

    def do(self, r):
        if not self.invocation: return
        response = self.responses.index(r)
        if self.app and response != 2: Permission.set_permission(None, "Shell", True, "Background", self.app, str(response))
        self.invocation.return_value(GLib.Variant("(ua{sv})", (0, {"result": get_variant(response)})))

class Request:
    requests = {}

    @staticmethod
    def export(handle, cancel):
        if handle in Request.requests: return
        if not hasattr(Request, "info"):
            Request.info = next((i for i in Portal.dbus.node_info.interfaces if i.name == f"{PT_ID}.Request"), False)
        Request.requests[handle] = {"id": Portal.dbus.connection.register_object(handle, Request.info, Request.call, None, None), "cancel": cancel}

    @staticmethod
    def call(connection=None, sender=None, path=None, i="", m="", p=None, inv=None): return Portal.handle_dbus(i=i, path=path, inv=inv, m=m, p=p)

    @staticmethod
    def get(path): return Request.requests.get(path, None)

    @staticmethod
    def remove(handle):
        request = Request.requests.pop(handle, None)
        if request: Portal.dbus.connection.unregister_object(request["id"])

class Session:
    sessions = {}

    @staticmethod
    def export(handle, cancel):
        if handle in Session.sessions: return
        if not hasattr(Session, "info"):
            Session.info = next((i for i in Portal.dbus.node_info.interfaces if i.name == f"{PT_ID}.Session"), False)
        Session.sessions[handle] = {"id": Portal.dbus.connection.register_object(handle, Session.info, Session.call, None, None), "cancel": cancel}

    @staticmethod
    def call(connection=None, sender=None, path=None, i="", m="", p=None, inv=None): return Portal.handle_dbus(i=i, path=path, inv=inv, m=m, p=p)

    @staticmethod
    def get(path): return Session.sessions.get(path, None)

    @staticmethod
    def remove(handle):
        session = Session.sessions.pop(handle, None)
        if session: Portal.dbus.connection.unregister_object(session["id"])

class Permission:
    dbus = None
    table_name = GObject.Property(type=str, default="", nick="Table")
    id = GObject.Property(type=str, default="", nick="ID")
    app = GObject.Property(type=str, default="")
    permissions = GObject.Property(type=str, default="")
    properties = ["table_name", "id", "app", "permissions"]
    table = "Permissions"

    @classmethod
    def clear(cls, *_):
        d = cls.get_data()
        resources = d.read(return_dict=True, force_tuple=True, table=Resource.table)
        permissions = d.read(return_dict=True, force_tuple=True, table=cls.table)
        ids = set((i["Table"], i["ID"]) for i in resources + permissions)
        for table, id in ids: cls.emit_changed(table, id, True, Resource.get_resource_data(table, id) or GLib.Variant("s", ""), cls.get_permissions(table, id))
        d.table_clear(table=cls.table)
        d.table_clear(table=Resource.table)

    @staticmethod
    def get_data(): return App.default.data

    @classmethod
    def get_permissions(cls, table, id):
        d = cls.get_data()
        result = {}
        for i in d.read(return_dict=True, force_tuple=True, table=cls.table, conditions='"Table" = ? AND "ID" = ?', conds=(table, id)):
            try:
                result[i["App"]] = json(i["Permissions"])
            except:
                result[i["App"]] = str(i["Permissions"])
            if not isinstance(result[i["App"]], str):
                result[i["App"]] = str(result[i["App"]])
        return result

    @classmethod
    def emit_changed(cls, table, id, deleted, data, permissions):
        if Permission.dbus: Permission.dbus.connection.emit_signal(None, DBUS.path(f"{PT_ID}.PermissionStore"), f"{PT_ID}.PermissionStore", "Changed", GLib.Variant("(ssbva{sas})", (table, id, deleted, data, permissions)))

    @classmethod
    def set_permission(cls, inv, table, create, id, app, permissions):
        d = cls.get_data()
        conditions = "\"Table\" = ? AND \"ID\" = ? AND \"App\" = ?"
        conds = (table, id, app)
        if not d.exists(table=cls.table, conditions=conditions, conds=conds):
            if create:
                v = {"Table": table, "ID": id, "App": app, "Permissions": permissions}
                d.new(table=cls.table, names=tuple(v.keys()), values=tuple(v.values()))
            else: return
        d.update(table=cls.table, conditions=conditions, conds=conds, column="Permissions", value=permissions)
        permissions = cls.get_permissions(table, id)
        cls.emit_changed(table, id, False, Resource.get_resource_data(table, id) or GLib.Variant("s", ""), permissions)
        if inv: inv.return_value(None)

    @classmethod
    def get_permission(cls, inv, table, id, app):
        d = cls.get_data()
        conditions = "\"Table\" = ? AND \"ID\" = ? AND \"App\" = ?"
        conds = (table, id, app)
        if d.exists(table=cls.table, conditions=conditions, conds=conds):
            permissions = json(d.read(table=cls.table, column="Permissions", conditions=conditions, conds=conds))
        else:
            permissions = []
        if inv: inv.return_value(GLib.Variant("(as)", (permissions,)))
        return permissions

    @classmethod
    def delete_permission(cls, inv, table, id, app):
        conditions = '"Table" = ? AND "ID" = ? AND "App" = ?'
        conds = (table, id, app)
        cls.get_data().delete(table=cls.table, conditions=conditions, conds=conds)
        data = Resource.get_resource_data(table, id)
        permissions = cls.get_permissions(table, id)
        cls.emit_changed(table, id, False, data if data else GLib.Variant("s", ""), permissions)
        if inv: inv.return_value(None)

class Resource:
    table_name = GObject.Property(type=str, default="", nick="Table")
    id = GObject.Property(type=str, default="", nick="ID")
    data = GObject.Property(type=str, default="")
    properties = ["table_name", "id", "data"]
    table = "Resources"

    @staticmethod
    def serialize(data): return data.print_(True)

    @staticmethod
    def deserialize(data):
        try: return GLib.Variant.parse(None, data)
        except: return get_variant("")

    @staticmethod
    def get_data(): return App.default.data

    @classmethod
    def get_resource_data(cls, table, id):
        s = cls.get_data().read(table=cls.table, column="Data", conditions='"Table" = ? AND "ID" = ?', conds=(table, id))
        return cls.deserialize(s) if s else GLib.Variant("s", "")

    @classmethod
    def lookup(cls, inv, table, id):
        permissions = Permission.get_permissions(table, id)
        data = cls.get_resource_data(table, id)
        if not data and not permissions: return inv.return_dbus_error("org.freedesktop.portal.Error.NotFound", "Resource not found")
        if inv: inv.return_value(GLib.Variant("(a{sas}v)", (permissions, data if data else GLib.Variant("s", ""))))

    @classmethod
    def list(cls, inv, table):
        d = cls.get_data()
        permissions = d.read(return_dict=True, force_tuple=True, table=Permission.table, column="ID", conditions='"Table" = ?', conds=(table,))
        resources = d.read(return_dict=True, force_tuple=True, table=cls.table, column="ID", conditions='"Table" = ?', conds=(table,))
        ids = list(dict.fromkeys([i["ID"] for i in permissions] + [i["ID"] for i in resources]))
        if inv: inv.return_value(GLib.Variant("(as)", (ids,)))

    @classmethod
    def set(cls, inv, table, create, id, app_permissions, data):
        d = cls.get_data()
        if not create and not d.exists(table=Permission.table, conditions='"Table" = ?', conds=(table,)): return
        d.delete(table=Permission.table, conditions='"Table" = ? AND "ID" = ?', conds=(table, id))
        for app, permissions in app_permissions.items(): d.new(table=Permission.table, names=("Table", "ID", "App", "Permissions"), values=(table, id, app, permissions))
        if not isinstance(data, GLib.Variant):
            data = get_variant(data)
        data_s = cls.serialize(data)
        if d.exists(table=cls.table, conditions='"Table" = ? AND "ID" = ?', conds=(table, id)): d.update(table=cls.table, conditions='"Table" = ? AND "ID" = ?', conds=(table, id), column="Data", value=data_s)
        else: d.new(table=cls.table, names=("Table", "ID", "Data"), values=(table, id, data_s))
        Permission.emit_changed(table, id, False, data, app_permissions)
        if inv: inv.return_value(None)

    @classmethod
    def set_value(cls, inv, table, create, id, data):
        d = cls.get_data()
        if not create and not d.exists(table=cls.table, conditions='"Table" = ?', conds=(table,)): return
        if not isinstance(data, GLib.Variant):
            data = get_variant(data)
        data_s = cls.serialize(data)
        if d.exists(table=cls.table, conditions='"Table" = ? AND "ID" = ?', conds=(table, id)): d.update(table=cls.table, conditions='"Table" = ? AND "ID" = ?', conds=(table, id), column="Data", value=data_s)
        else: d.new(table=cls.table, names=("Table", "ID", "Data"), values=(table, id, data_s))
        Permission.emit_changed(table, id, False, data, Permission.get_permissions(table, id))
        if inv: inv.return_value(None)

    @classmethod
    def delete(cls, inv, table, id):
        d = cls.get_data()
        permissions = Permission.get_permissions(table, id)
        data = cls.get_resource_data(table, id)
        d.delete(table=Permission.table, conditions='"Table" = ? AND "ID" = ?', conds=(table, id))
        d.delete(table=cls.table, conditions='"Table" = ? AND "ID" = ?', conds=(table, id))
        Permission.emit_changed(table, id, True, data if data else GLib.Variant("s", ""), permissions)
        if inv: inv.return_value(None)

class Print:
    tokens = {}
    next_token = 1

    @staticmethod
    def finish(inv, handle, response, results=None):
        Request.remove(handle)
        if inv: inv.return_value(GLib.Variant("(ua{sv})", (response, results or {})))

    @staticmethod
    def prepare(inv, handle, app_id, parent_window, title, settings, page_setup, options):
        cancellable = Gio.Cancellable.new()
        Request.export(handle, cancellable.cancel)
        dialog = Gtk.PrintDialog.new()
        dialog.set_title(title or "Print")
        dialog.set_modal(options.get("modal", True))
        if options.get("accept_label"): dialog.set_accept_label(options["accept_label"].replace("_", ""))
        try:
            if settings: dialog.set_print_settings(Gtk.PrintSettings.new_from_gvariant(GLib.Variant("a{sv}", settings)))
            if page_setup: dialog.set_page_setup(Gtk.PageSetup.new_from_gvariant(GLib.Variant("a{sv}", page_setup)))
        except Exception as e:
            print("Print:", e)
        def done(dialog, result, data):
            try:
                setup = dialog.setup_finish(result)
                token = Print.next_token
                Print.next_token += 1
                Print.tokens[token] = (app_id, setup)
                results = {"settings": setup.get_print_settings().to_gvariant(), "page-setup": setup.get_page_setup().to_gvariant(), "token": GLib.Variant("u", token)}
                Print.finish(inv, handle, 0, results)
            except GLib.Error:
                Print.finish(inv, handle, 1)
        dialog.setup(None, cancellable, done, None)

    @staticmethod
    def print_file(inv, handle, app_id, parent_window, title, fd_index, options):
        fd_list = inv.get_message().get_unix_fd_list()
        fd = fd_list.get(fd_index)
        token = options.get("token")
        saved = Print.tokens.get(token) if token else None
        if saved and saved[0] != app_id: saved = None
        if token and not saved:
            close(fd)
            return Print.finish(inv, handle, 2)
        cancellable = Gio.Cancellable.new()
        Request.export(handle, cancellable.cancel)
        file, iostream = Gio.File.new_tmp("shell-print-XXXXXX")
        temp_path = file.get_path()
        stream = iostream.get_output_stream()
        try:
            with fdopen(fd, "rb") as source:
                while chunk := source.read(65536): stream.write_all(chunk)
            stream.close(None)
            iostream.close(None)
        except Exception as e:
            iostream.close(None)
            file.delete(None)
            print("Print:", e)
            return Print.finish(inv, handle, 2)
        dialog = Gtk.PrintDialog.new()
        dialog.set_title(title or "Print")
        dialog.set_modal(options.get("modal", True))
        file = Gio.File.new_for_path(temp_path)
        setup = saved[1] if saved else None
        def done(dialog, result, data):
            try:
                dialog.print_file_finish(result)
                Print.finish(inv, handle, 0)
            except GLib.Error:
                Print.finish(inv, handle, 1)
            finally:
                file.delete(None)
                if token: Print.tokens.pop(token, None)
        dialog.print_file(None, setup, file, cancellable, done, None)

class PipewireObject(ListObject):
    display_icon = GObject.Property(type=object)
    props = GObject.Property(type=object)
    params = GObject.Property(type=object)
    title = GObject.Property(type=str, default="")
    media_class = GObject.Property(type=str, default="")
    name = GObject.Property(type=str, default="")
    id = GObject.Property(type=str)
    selected = GObject.Property(type=int)
    model = GObject.Property(type=Gio.ListModel)
    changing = GObject.Property(type=bool, default=False)

    def __init__(self, obj):
        super().__init__(id=obj["id"])
        self.load_obj(obj)
        PipewireObject.objects.append(self)

    def load_obj(self, obj):
        self.changing = True
        info = obj.get("info", {}) or {}
        id = str(obj["id"])
        if id != self.id:
            self.id = id
        params = info.get("params", {})
        if self.params != params:
            self.params = params
        props = info.get("props", {})
        if props != self.props:
            self.props = props
        name = self.props.get("node.name", "")
        if self.name != name:
            self.name = name
        c = self.props.get("media.class", "")
        if self.media_class != c:
            self.media_class = c
        self.changing = False

PipewireObject.objects = List(PipewireObject, "id", static=True)

class PipewireDevice(PipewireObject):
    input = GObject.Property(type=List)
    output = GObject.Property(type=List)
    input_selected = GObject.Property(type=int)
    output_selected = GObject.Property(type=int)
    def __init__(self, obj):
        super().__init__(obj)
        self.params = self.params
        self.props = self.props

    def changed(self, p):
        name = p if isinstance(p, str) else p.get_name()
        if name == "changing": return
        if name == "props":
            self.changing = True
            title = self.props.get("device.description", "") or self.props.get("device.name", "")
            if self.title != title:
                self.title = title
            v = self.props["device.icon-name"] if "device.icon-name" in self.props else None
            if getattr(self.display_icon, "name", None) != v:
                self.display_icon = Gio.ThemedIcon.new_with_default_fallbacks(v) if v else None
                if self.display_icon:
                    self.display_icon.name = v
            self.changing = False
            return
        if name == "params":
            self.changing = True
            profiles = self.params.get("EnumProfile")
            l = [str(i.get("description", "") or i.get("name", "") or i.get("index", "")) for i in (profiles or [])]
            if l != [i.get_string() for i in (self.model or [])]:
                self.model = List(Gtk.StringObject, list=l)
            profile = next(iter(self.params["Profile"]), {}).get("index", 0)
            for n, i in enumerate(profiles):
                if i["index"] == profile:
                    if self.selected != n:
                        self.selected = n
                    break
            routes = [i for i in self.params.get("EnumRoute", [])]
            for i in ("input", "output"):
                l = [it for it in routes if it["direction"] == i.title()]
                l2 = next((it for it in self.params.get("Route", []) if it["direction"] == i.title()), False)
                if l2:
                    n = next((n for n, it in enumerate(l) if it["index"] == l2["index"]), 0)
                    if getattr(self, f"{i}_selected", None) != n: setattr(self, f"{i}_selected", n)
                l = [str(it.get("description", "") or it.get("name", "")) for it in l]
                if l != [it.get_string() for it in (self.get_property(i) or [])]: setattr(self, i, List(Gtk.StringObject, list=l))
            self.changing = False
            return
        if self.changing: return
        if name == "selected":
            i = self.params.get("EnumProfile", [{"index": 0}])[self.selected]
            if PipewireManager.wpctl: Spawner(f"{PipewireManager.wpctl} set-profile {self.id} {i['index']}")
            else: Spawner(f"pw-cli set-param {self.id} Profile '{{ index = {i['index']} }}'")
        if name.startswith(("input-", "output-")) and name.endswith("-selected"):
            v = self.get_property(name)
            name = name.split("-selected", 1)[0].title()
            e = next((it for it in self.params.get("Route", []) if it["direction"] == name), False)
            i = [i for i in self.params.get("EnumRoute", []) if i["direction"] == name][v]
            device = e["device"] if e and e["device"] in i["devices"] else next(iter(i["devices"]), 0)
            v = self.get_property(name.lower())
            node = next((i for i in PipewireNode.list if i.device == self and i.model == v), None)
            if PipewireManager.wpctl and node: Spawner(f"{PipewireManager.wpctl} set-route {node.id} {i['index']}")
            else: Spawner(f"pw-cli set-param {self.id} Route '{{ index = {i['index']}, device = {device}, save = true }}'")

    @staticmethod
    def filter(i): return isinstance(i, PipewireDevice)

    list = Gtk.FilterListModel(filter=Gtk.CustomFilter.new(filter), model=PipewireObject.objects)

class PipewireNode(PipewireObject):
    mute = GObject.Property(type=bool, default=False)
    can_link = GObject.Property(type=bool, default=False)
    default = GObject.Property(type=bool, default=False)
    locked = GObject.Property(type=bool, default=False)
    device = GObject.Property(type=PipewireDevice)
    channels = GObject.Property(type=List)
    input_ports = GObject.Property(type=Gio.ListModel)
    links_model = GObject.Property(type=Gio.ListModel)
    links = GObject.Property(type=GObject.Strv)

    def __init__(self, obj):
        super().__init__(obj)
        def f(i): return i.node == self
        self.input_ports = Gtk.FilterListModel(filter=Gtk.CustomFilter.new(f), model=PipewirePort.list)
        def f2(i): return i.output_node == self
        self.links_model = Gtk.FilterListModel(filter=Gtk.CustomFilter.new(f2), model=PipewireLink.list)
        self.links_model.connect("items-changed", self.__class__.links_changed, self)
        self.input_ports.bind_property("n-items", self, "can-link", DEFAULT_BIND, bool_bind)
        if self.media_class in ("Audio/Sink", "Audio/Source"):
            p = "input" if self.media_class == "Audio/Source" else "output"
            if p == "input": PipewireManager.bind_property("default-audio-source", self, "default", DEFAULT_BIND, self.__class__.default_bind)
            if p == "output": PipewireManager.bind_property("default-audio-sink", self, "default", DEFAULT_BIND, self.__class__.default_bind)
            self.device = PipewireObject.objects[str(self.props.get("device.id"))]
            if self.device:
                self.device.bind_property(p, self, "model", DEFAULT_BIND)
                self.device.bind_property(p + "-selected", self, "selected", SYNC_BIND)
        if self.media_class == "Stream/Output/Video" and (self.title or "").startswith("shell-screencast-") and self.title.rsplit("-", 1)[-1].isdigit():
            session = self.title.rsplit("-", 1)[-1]
            session = ScreenCast.sessions.get(session, {})
            if session:
                session["Node ID"], session["Object ID"] = int(self.id), int(self.props["object.id"])
        self.props = self.props
        self.params = self.params

    @staticmethod
    def links_changed(m, a=None, b=None, c=None, self=None):
        if not self: return
        self.changing = True
        self.links = [i.title for i in m]
        self.changing = True

    def changed(self, p):
        name = p if isinstance(p, str) else p.get_name()
        if name == "changing": return
        if name == "props":
            self.changing = True
            title = self.props.get("media.title", "") or self.props.get("media.name", "") or self.props.get("application.name", "") or self.props.get("node.description", "") or self.props.get("node.name", "")
            if title in ("Playback Stream", "Audio Stream"):
                title = self.props.get("application.name", "")
            if self.title != title:
                self.title = title
            app = self.props.get("application.id", "") or self.props.get("pipewire.access.portal.app_id", "")
            app = DesktopApp.list.get_model()[app + ".desktop"] if app else None
            icon = ""
            if app:
                app.bind_property("display-icon", self, "display-icon", DEFAULT_BIND)
                icon = app.display_icon
            elif "device.icon-name" in self.props:
                icon = Gio.ThemedIcon.new_with_default_fallbacks(self.props["device.icon-name"])
            else:
                if self.media_class == "Stream/Output/Audio":
                    icon = "audio-x-generic"
                if self.media_class == "Stream/Input/Audio":
                    icon = "audio-headphones"
                if self.media_class == "Audio/Sink":
                    icon = "audio-headphones"
                if self.media_class == "Audio/Source":
                    icon = "microphone"
            if self.display_icon != icon:
                self.display_icon = icon
            self.changing = False
            return
        if name == "params":
            self.changing = True
            if self.device:
                routes = self.device.params.get("Route", [])
                p = next((r.get("props", {}) for r in routes if r.get("direction") == ("Output" if self.media_class == "Audio/Sink" else "Input")), {})
            else:
                p = next(iter(self.params.get("Props", [])), {})
            mute = p.get("mute", False)
            if self.mute != mute:
                self.mute = mute
            channels, channel_map = p.get("channelVolumes", []), set(p.get("channelMap", []))
            volumes = dict(zip(channel_map, channels)) if channels else None
            if set(i.name for i in (self.channels or [])) == channel_map and volumes:
                for k, v in volumes.items():
                    i = self.channels[k]
                    i.changing = True
                    i.value = max(0.0, v) ** (1 / 3)
                    i.changing = False
            else:
                for i in (self.channels or []):
                    i.changing = True
                    i.node = None
                    i.changing = False
                self.channels = List(Channel, "name", [{"name": k, "value": max(0.0, v) ** (1 / 3), "node": self} for k, v in volumes.items()]) if volumes else None
                l = all(i.value == self.channels[0].value for i in self.channels) if self.channels else False
                if self.locked != l:
                    self.locked = l
            self.changing = False
            return
        if self.changing: return
        if name == "mute":
            if PipewireManager.wpctl: Spawner(f"{PipewireManager.wpctl} set-mute {self.id} toggle")
            else: Spawner(f"pw-cli set-param {self.id} Props '{{ mute = {'true' if self.mute else 'false'} }}'")
        if name == "default" and self.media_class in ("Audio/Source", "Audio/Sink") and self.default:
            if PipewireManager.wpctl: Spawner(f"{PipewireManager.wpctl} set-default {self.id}")
            else: Spawner(f"pw-metadata -n default 0 default.audio.{self.media_class.rsplit('/', 1)[-1].lower()} '{{\"name\":\"{self.name}\"}}' Spa:String:JSON")

    @staticmethod
    def default_bind(b, v):
        self = b.get_property("target")
        self.changing = True
        v = v == self.name
        Task.invoke(setattr, self, "changing", False)
        return v

    @staticmethod
    def to_string(self): return Gtk.StringObject.new(self.title)

    @staticmethod
    def filter(i): return isinstance(i, PipewireNode)

    list = Gtk.FilterListModel(filter=Gtk.CustomFilter.new(filter), model=PipewireObject.objects)

for k, v in {"recording": "Stream/Input/Audio", "playback": "Stream/Output/Audio", "output": "Audio/Sink", "input": "Audio/Source"}.items(): setattr(PipewireNode, k, Gtk.FilterListModel(filter=Gtk.StringFilter(search=v, match_mode=Gtk.StringFilterMatchMode.EXACT, ignore_case=False, expression=Gtk.PropertyExpression.new(PipewireObject, None, "media-class")), model=PipewireNode.list))

PipewireNode.recordable = Gtk.FilterListModel(filter=Gtk.BoolFilter(expression=Gtk.PropertyExpression.new(PipewireNode, None, "can-link")), model=PipewireNode.list)
PipewireNode.recordable_options = Gtk.FlattenListModel.new(List(Gio.ListModel, None, [Gtk.StringList.new(["None"]), Gtk.MapListModel.new(PipewireNode.recordable, PipewireNode.to_string)]))

class Channel(ListObject):
    name = GObject.Property(type=str, default="")
    node = GObject.Property(type=PipewireNode)
    value = GObject.Property(type=float, minimum=0.0, default=0.0, maximum=20.0)
    changing = GObject.Property(type=bool, default=False)

    def changed(self, p):
        name = p if isinstance(p, str) else p.get_name()
        if name == "changing": return
        if self.changing: return
        if name == "value":
            volumes = [(self.value if self.node.locked else i.value) ** 3 for i in self.node.channels]
            volume_string = " ".join(f"{v:.6f}" for v in volumes)
            if self.node.device:
                routes = self.node.device.params.get("Route", [])
                route = next((r for r in routes if r.get("direction") == ("Output" if self.node.media_class == "Audio/Sink" else "Input")), None)
                if self.node.locked and PipewireManager.wpctl: Spawner(f"{PipewireManager.wpctl} set-volume {self.node.id} {self.value * 100:.0f}%")
                elif route: Spawner(f"pw-cli set-param {self.node.device.id} Route '{{ index = {route['index']}, device = {route['device']}, props = {{ channelVolumes = [ {volume_string} ] }} }}'")
            else:
                if self.node.locked and PipewireManager.wpctl: Spawner(f"{PipewireManager.wpctl} set-volume {self.node.id} {self.value * 100:.0f}%")
                else: Spawner(f"pw-cli set-param {self.node.id} Props '{{ channelVolumes = [ {volume_string} ] }}'")

class PipewirePort(PipewireObject):
    direction = GObject.Property(type=str)
    node = GObject.Property(type=PipewireNode)

    def __init__(self, obj):
        super().__init__(obj)
        self.props = self.props

    def load_obj(self, obj):
        super().load_obj(obj)
        self.changing = True
        self.direction = self.props.get("port.direction", "")
        self.node = PipewireObject.objects[str(self.props["node.id"])]
        self.name = self.props.get("port.name", "Unknown")
        self.title = f"{self.node.title} - {self.name}"
        self.changing = False

    @staticmethod
    def filter(i): return isinstance(i, PipewirePort)

    list = Gtk.FilterListModel(filter=Gtk.CustomFilter.new(filter), model=PipewireObject.objects)

PipewirePort.input = Gtk.FilterListModel(filter=Gtk.StringFilter(search="in", match_mode=Gtk.StringFilterMatchMode.EXACT, ignore_case=False, expression=Gtk.PropertyExpression.new(PipewirePort, None, "direction")), model=PipewirePort.list)

class PipewireLink(PipewireObject):
    input_port = GObject.Property(type=PipewirePort)
    input_node = GObject.Property(type=PipewireNode)
    output_port = GObject.Property(type=PipewirePort)
    output_node = GObject.Property(type=PipewireNode)

    def __init__(self, obj):
        super().__init__(obj)

    def load_obj(self, obj):
        super().load_obj(obj)
        self.changing = True
        info = obj.get("info", {}) or {}
        for i in ("out", "in"):
            setattr(self, f"{i}put_port", PipewireObject.objects[str(info.get(f"{i}put-port-id"))])
            setattr(self, f"{i}put_node", PipewireObject.objects[str(info.get(f"{i}put-node-id"))])
        self.title = f"{self.output_port.name} → {self.input_port.title}"
        self.changing = False

    @staticmethod
    def filter(i): return isinstance(i, PipewireLink)

    list = Gtk.FilterListModel(filter=Gtk.CustomFilter.new(filter), model=PipewireObject.objects)

class PipewireTag(Tag):
    @staticmethod
    def remove(b):
        tag = b.get_ancestor(Tag)
        item = b.get_ancestor(ListItem).item
        n = [i for i in tag.get_parent()].index(tag)
        Spawner(f"pw-cli destroy {item.links_model.get_item(n).id}")

class PipewireItem:
    def __init__(self, actions=True, mute=True, volume=True, link=True, model=True):
        super().__init__(child=Gtk.Box(css_name="content", hexpand=True))
        self.image = Gtk.Image(valign=Gtk.Align.CENTER)
        self.image.add_css_class("icon")
        self.get_child().append(self.image)
        box = Gtk.Box(hexpand=True, valign=Gtk.Align.CENTER, orientation=Gtk.Orientation.VERTICAL)
        self.get_child().append(box)
        self.title = Gtk.Label(css_name="title", halign=Gtk.Align.START, ellipsize=Pango.EllipsizeMode.END)
        if actions:
            b = Gtk.Box(hexpand=True)
            b.append(self.title)
            box.append(b)
            self.actions = Gtk.Box(css_classes=["actions", "linked"], halign=Gtk.Align.END, hexpand=True)
            b.append(self.actions)
        else:
            box.append(self.title)
        if actions and mute:
            self.mute = Button(t=Gtk.ToggleButton, tooltip_text="Mute", icon_name="audio-volume-muted")
            self.actions.append(self.mute)
        if volume:
            self.volume = Adw.Bin(css_name="volume")
            box.append(self.volume)
            if actions:
                self.lock = Button(callback=self.__class__.lock_toggle, bindings=[(None, "tooltip-text", None, "icon-name", DEFAULT_BIND, self.__class__.lock_icon_bind)])
                self.actions.append(self.lock)
        if link:
            self.link = Button(t=Gtk.ToggleButton, icon_name="insert-link-symbolic", tooltip_text="Link")
            self.actions.prepend(self.link)
            self.links = TagRow(title="Links", drag=False, tag_class=PipewireTag)
            group = Adw.PreferencesGroup()
            self.from_combo = Adw.ComboRow(enable_search=True, title="From", expression=Gtk.PropertyExpression.new(PipewireObject, None, "name"))
            t = Adw.ComboRow(enable_search=True, title="To", expression=Gtk.PropertyExpression.new(PipewireObject, None, "title"), model=PipewirePort.input)
            for i in (self.from_combo, t):
                group.add(i)
                PipewireItem.model_wrap(i)
            self.links.prompt = Prompt(callback=PipewireItem.do_add_link, heading="New Link", extra_child=group)
            self.links.prompt.tagrow = self.links
            group = Adw.PreferencesGroup()
            group.add(self.links)
            revealer = Gtk.Revealer(child=group)
            self.link.bind_property("active", revealer, "reveal-child", DEFAULT_BIND)
            box.append(revealer)
        if model:
            self.model = Gtk.DropDown(show_arrow=False, enable_search=True, visible=False)
            self.actions.append(self.model)
            Task.invoke(self.__class__.model_wrap, self.model)
            self.model.connect("notify::model", self.__class__.dropdown_model_changed)

    @staticmethod
    def lock_toggle(b):
        i = b.get_ancestor(ListItem).item
        i.locked = not i.locked

    @staticmethod
    def lock_bind(b, v): return v == "Lock Channels"

    @staticmethod
    def lock_icon_bind(b, v): return f"padlock-{'closed' if 'Unlock' in (v or '') else 'open'}-symbolic"

    @staticmethod
    def lock_tooltip_bind(b, v): return "Unlock Channels" if v else "Lock Channels"

    @staticmethod
    def model_wrap(w, *_):
        w.connect("notify::selected-item", PipewireItem.try_model_wrap)
        if isinstance(w, Gtk.DropDown):
            w = w.get_template_child(Gtk.DropDown, "button_item")
        if isinstance(w, Adw.ComboRow):
            w = w.get_template_child(Adw.ComboRow, "current")
        w.connect("map", PipewireItem.try_model_wrap)
        PipewireItem.try_model_wrap(w)

    @staticmethod
    def try_model_wrap(w, *_): Task.invoke(PipewireItem.do_model_wrap, w)

    @staticmethod
    def do_model_wrap(w, *_):
        if isinstance(w, Gtk.DropDown):
            w = w.get_template_child(Gtk.DropDown, "button_item")
        if isinstance(w, Adw.ComboRow):
            w = w.get_template_child(Adw.ComboRow, "current")
        while w.get_first_child():
            w = w.get_first_child()
        if isinstance(w, Gtk.Label): w.set_properties(ellipsize=Pango.EllipsizeMode.NONE, wrap=True)

    @staticmethod
    def do_add_link(d):
        group = d.get_extra_child()
        f = group.get_row(0).get_selected_item()
        t = group.get_row(1).get_selected_item()
        Spawner(f"pw-link {f.node.id}:{f.id} {t.node.id}:{t.id}")
        d.close()

    @staticmethod
    def dropdown_model_changed(m, *_):
        b = getattr(m, "binding", None)
        if b: b.unbind()
        m.binding = m.get_model().bind_property("n-items", m, "visible", DEFAULT_BIND, bool_bind) if m.get_model() else None

    @staticmethod
    def do_icon_bind(b, v):
        image = b.get_property("target")
        if isinstance(v, Gio.File): image.set_from_file(v.get_path())
        elif isinstance(v, Gdk.Paintable): image.set_from_paintable(v)
        elif isinstance(v, Gio.Icon): image.set_from_gicon(v)
        elif isinstance(v, str): image.set_from_icon_name(v)
        else: image.set_from_icon_name("image-missing")
        return ""

    @staticmethod
    def volume_bind(b, v):
        volume = b.get_property("target")
        self = volume.get_ancestor(ListItem)
        lock = getattr(self, "lock", False)
        for i in getattr(volume, "bindings", []): i.unbind()
        volume.bindings = []
        box = Gtk.Box(css_name="channels", orientation=Gtk.Orientation.VERTICAL)
        for n, i in enumerate(v or []):
            s = Gtk.Scale(orientation=Gtk.Orientation.HORIZONTAL, adjustment=Gtk.Adjustment.new(0, 0, 1, 0.01, 0.10, 0.00))
            if n != 0 and lock: lock.bind_property("tooltip-text", s, "visible", DEFAULT_BIND, self.__class__.lock_bind)
            volume.bindings.append(i.bind_property("value", s.get_adjustment(), "value", SYNC_BIND, PipewireItem.max_volume_bind))
            s.get_adjustment().bind_property("value", s, "tooltip-text", DEFAULT_BIND, self.__class__.format_func)
            box.append(s)
        return box

    @staticmethod
    def format_func(b, v): return f"{v * 100:.0f}%"

    @staticmethod
    def max_volume_bind(b, v): return min(v, 1.0)

    def bind(self):
        self.bindings.append(self.item.bind_property("title", self.title, "label", DEFAULT_BIND))
        if getattr(self, "volume", False): self.bindings.append(self.item.bind_property("channels", self.volume, "child", DEFAULT_BIND, self.__class__.volume_bind))
        if getattr(self, "lock", False): self.bindings.append(self.item.bind_property("locked", self.lock, "tooltip-text", DEFAULT_BIND, self.__class__.lock_tooltip_bind))
        self.bindings.append(self.item.bind_property("display-icon", self.image, "name", DEFAULT_BIND, self.__class__.do_icon_bind))
        if getattr(self, "mute", False): self.bindings.append(self.item.bind_property("mute", self.mute, "active", SYNC_BIND))
        if getattr(self, "link", False):
            self.bindings.append(self.item.bind_property("can-link", self.link, "visible", DEFAULT_BIND))
            self.bindings.append(self.item.bind_property("input-ports", self.from_combo, "model", DEFAULT_BIND))
            self.bindings.append(self.item.bind_property("links", self.links, "tags", SYNC_BIND))
        if getattr(self, "model", False):
            self.bindings.append(self.item.bind_property("model", self.model, "model", DEFAULT_BIND))
            self.bindings.append(self.item.bind_property("selected", self.model, "selected", SYNC_BIND))

class PipewireStreamItem(PipewireItem, ListItem):
    def __init__(self): super().__init__()

    def bind(self): super().bind()

class PipewireAudioItem(PipewireItem, ListItem):
    def __init__(self):
        super().__init__()
        self.default = Button(t=Gtk.ToggleButton, icon_name="emblem-default", tooltip_text="Default")
        self.actions.prepend(self.default)

    def bind(self):
        super().bind()
        self.bindings.append(self.item.bind_property("default", self.default, "active", SYNC_BIND))

class PipewireDeviceItem(PipewireItem, ListItem):
    def __init__(self):
        super().__init__(mute=False, volume=False, link=False)

class PipewireManager(Adw.Bin):
    wpctl = ""
    default_audio_sink = GObject.Property(type=str)
    default_audio_source = GObject.Property(type=str)
    def __init__(self):
        global PipewireManager
        PipewireManager = self
        page = GroupsPage()
        super().__init__(child=page)
        l = [App.default.data_folder.get_path(), "/usr/bin", "/bin"]
        if FLATPAK_ID: l.extend(["/run/host/root/bin", "/run/host/root/usr/bin"])
        for i in l:
            f = Path(i, "wpctl")
            if exists(f):
                PipewireManager.wpctl = f
                break
        self.add_css_class("audio")
        for n, g in enumerate((("playback", "recording"), ("input", "output"), ("devices",))):
            group = Adw.PreferencesGroup()
            for i in g:
                r = Adw.ExpanderRow(title=i.title())
                view = Gtk.ListView(show_separators=True, model=Gtk.NoSelection())
                view.set_factory(getattr(PipewireStreamItem if n == 0 else PipewireAudioItem if n == 1 else PipewireDeviceItem, "factory"))
                view.set_css_classes(["separators"])
                o = Gtk.Overlay(css_name="class", child=view)
                s = Gtk.Label(label=f"No {i.title().rstrip('s')}s", css_classes=["heading"])
                view.get_model().bind_property("n-items", s, "visible", DEFAULT_BIND, invert_bool_bind)
                o.add_overlay(s)
                row = Adw.PreferencesRow(selectable=False, activatable=False, focusable=False, child=o)
                r.add_row(row)
                view.get_model().set_model(PipewireDevice.list if i == "devices" else getattr(PipewireNode, i))
                group.add(r)
            page.add(group)
        self.decoder = JSONDecoder()
        self.utf8_decoder = getincrementaldecoder("utf-8")()
        self.buffer = ""
        from shutil import which
        if which("pw-dump"):
            self.process = Popen(["pw-dump", "-m", "--no-colors", "--raw"], stdout=PIPE, stderr=DEVNULL, bufsize=0)
            fd = self.process.stdout.fileno()
            GLib.io_add_watch(fd, GLib.IOCondition.IN | GLib.IOCondition.HUP, self.on_stdout)

    def on_stdout(self, fd, condition):
        if condition & GLib.IOCondition.HUP: return False
        try:
            chunk = read(fd, 65536)
        except BlockingIOError: return True
        if not chunk: return False
        self.buffer += self.utf8_decoder.decode(chunk)
        while self.buffer.strip():
            self.buffer = self.buffer.lstrip()
            try:
                data, index = self.decoder.raw_decode(self.buffer)
            except JSONDecodeError: break
            self.buffer = self.buffer[index:]
            dump = {}
            for i in data:
                type = i.get("type", "")
                if not type or type in ("PipeWire:Interface:Link", "PipeWire:Interface:Device", "PipeWire:Interface:Node", "PipeWire:Interface:Port"):
                    e = PipewireObject.objects[str(i["id"])]
                    if e:
                        if not type or i.get("info") == None:
                            PipewireObject.objects.remove(e)
                            continue
                        e.load_obj(i)
                        continue
                    if not type or i.get("info") == None: continue
                if type: dump.setdefault(type, []).append(i)
            for i in dump.get("PipeWire:Interface:Device", []): PipewireDevice(i)
            d = False
            for i in dump.get("PipeWire:Interface:Node", []):
                d = True
                PipewireNode(i)
            for i in dump.get("PipeWire:Interface:Metadata", []):
                if i.get("props", {}).get("metadata.name", "") == "default":
                    for i in i["metadata"]:
                        if i.get("key", "") == "default.audio.sink":
                            self.default_audio_sink = str(i["value"]["name"])
                        if i.get("key", "") == "default.audio.source":
                            self.default_audio_source = str(i["value"]["name"])
            for i in dump.get("PipeWire:Interface:Port", []):
                PipewirePort(i)
                d = True
            for i in dump.get("PipeWire:Interface:Link", []): PipewireLink(i)
            if d:
                f = PipewireNode.recordable.get_filter()
                PipewireNode.recordable.set_filter(None)
                PipewireNode.recordable.set_filter(f)
        return True

    @staticmethod
    def icon_bind(b, v): return f"go-{'up' if v else 'down'}-symbolic"

class App(App):
    @staticmethod
    def handle_dbus(dbus=None, connection=None, sender=None, path=None, i="", m="", p=None, inv=None):
        if i == PL_ID: return Player.handle_dbus(dbus=dbus, connection=connection, sender=sender, path=path, i=i, m=m, p=p, inv=inv)
        if m in ("Controllers", "Audio", "Vaults", "Notifications", "Clipboard"): Settings.toggle_popout(m)
        if m == "CursorButton": Pointer.send(key=p[0], hold=p[1], release=p[2])
        if m == "CursorScroll": Pointer.scroll(x=p[0], y=p[1])
        if m == "CursorMotion": Pointer.mouse(x=p[0], y=p[1])
        if m == "ScreenRecord": ScreenCast(audio_select=True)
        if m == "Settings": Settings.do()
        if m == "Screenshot": return Screenshot.do(data=inv or False)
        if m == "ScreenshotArea": return Screenshot.do(data=inv or False, interactive=True)
        if m == "Exit": sys.exit()
        if m == "Key": Keyboard.send(key=p[0], hold=p[1], release=p[2])
        if m == "Keyboard": Keyboard.do()
        if m == "Copy": Clipboard.set(p[0])
        if m == "Paste":
            v = ""
            item = ClipboardData.list[0]
            if item and "text/plain;charset=utf-8" in item.mimetypes:
                v = item.mimetypes["text/plain;charset=utf-8"].decode()
            return inv.return_value(GLib.Variant("(s)", (v,))) if inv else None
        if m == "Apps": Apps.do()
        if m == "Player": Player.do()
        if m == "ColorScheme":
            Settings.color_scheme = Adw.ColorScheme.FORCE_DARK if Settings.color_scheme == Adw.ColorScheme.FORCE_LIGHT else Adw.ColorScheme.FORCE_LIGHT
        if m == "Palette": Palette.do()
        return inv.return_value(None) if inv else None

    @staticmethod
    def shutdown(a):
        App.default.data.data.close()
        for i in [i for i in Controller.list]: i.remove()

    @staticmethod
    def command_line(app, cmd):
        options = cmd.get_options_dict().end().unpack()
        args = cmd.get_arguments()
        for i in args[1:]: AppChooser(options={"uri": (("file://" if not i.startswith(("file://", "https://", "http://")) else "") + i) if isinstance(i, str) else i.get_uri(),})
        if "install-portal" in options: Task(app.install_portal).start()
        return 0

    def install_portal(self):
        name = INFO["ID"].rsplit(".", 1)[-1]
        t = f"[portal]\nDBusName=org.freedesktop.impl.portal.desktop.{name}\nInterfaces="
        t += ";".join([i for i in Portal.dbus.interfaces if not i.endswith(("Request", "Session"))])
        Spawner(["pkexec", "tee", f"/usr/share/xdg-desktop-portal/portals/{name}.portal"], read_func=print_args, input=t)
        return 0

    @staticmethod
    def default_show_about(*_):
        if App.default.about.get_mapped(): App.default.about.close()
        App.default.about.present(Settings if Settings.get_visible() and Settings.get_mapped() else None)

class Portal:
    def __init__(self):
        self.__class__.dbus = DBUS(PORTAL_DBUS, f"{PT_ID}.desktop.Shell", PORTAL_PATH, self.handle_dbus, register=False)
        Permission.dbus = DBUS(PERMISSION_STORE_DBUS, f"{PT_ID}.PermissionStore", DBUS.path(f"{PT_ID}.PermissionStore"), self.handle_dbus, register=False)
        self.sync()

    @classmethod
    def sync(cls):
        if Settings.portals:
            cls.dbus.register()
            Permission.dbus.register()
            d = f"{INFO['ID']}.desktop"
            if not FLATPAK_ID:
                try:
                    Install.do_desktop(INFO)
                    if Spawner("xdg-settings get default-web-browser").output.strip() != d: Spawner(f"xdg-settings set default-web-browser {d}")
                except: pass
            try:
                for i in INFO["MimeTypes"]: Spawner(f"gio mime {i} {d}")
            except: pass
        else:
            cls.dbus.unregister()
            Permission.dbus.unregister()

    @staticmethod
    def handle_dbus(dbus=None, connection=None, sender=None, path=None, i="", m="", p=None, inv=None):
        if m == "Inhibit":
            handle, app_id, window, flags, options = p
            reason = options.get("reason", "Application request")
            reason = reason.unpack() if isinstance(reason, GLib.Variant) else reason
            what = [name for flag, name in ((4, "sleep"), (8, "idle")) if flags & flag]
            if flags & 3: return inv.return_dbus_error("org.freedesktop.DBus.Error.NotSupported", "Logout and user switching inhibition are not supported")
            fd = None
            try:
                if SYSTEM and what:
                    proxy = Gio.DBusProxy.new_sync(SYSTEM, Gio.DBusProxyFlags.NONE, None, "org.freedesktop.login1", "/org/freedesktop/login1", "org.freedesktop.login1.Manager", None)
                    reply, fd_list = proxy.call_with_unix_fd_list_sync("Inhibit", GLib.Variant("(ssss)", (" ".join(what), app_id or "Unknown application", reason, "block")), Gio.DBusCallFlags.NONE, 5000, None, None)
                    fd = fd_list.get(reply.unpack()[0])
                    def f():
                        if fd != None: close(fd)
                    Request.export(handle, f)
                return inv.return_value(None)
            except Exception as e:
                if fd != None: close(fd)
                return inv.return_dbus_error("org.freedesktop.DBus.Error.Failed", str(e))
        if m == "CreateMonitor": return inv.return_value(GLib.Variant("(u)", (1,)))
        if m == "QueryEndResponse": return inv.return_value(None)
        if m == "PreparePrint": return Print.prepare(inv, *p)
        if m == "Print": return Print.print_file(inv, *p)
        if i.endswith("PermissionStore"):
            body = inv.get_message().get_body()
            p = [body.get_child_value(n).unpack() for n in range(body.n_children())]
            if m in ("Set",): p[4] = body.get_child_value(4).get_variant()
            if m == "SetValue": p[3] = body.get_child_value(3).get_variant()
        if m == "Lookup": return Resource.lookup(inv, *p)
        if m == "List": return Resource.list(inv, *p)
        if m == "Delete": return Resource.delete(inv, *p)
        if m == "Set": return Resource.set(inv, *p)
        if m == "SetValue": return Resource.set_value(inv, *p)
        if m == "DeletePermission": return Permission.delete_permission(inv, *p)
        if m == "SetPermission": return Permission.set_permission(inv, *p)
        if m == "GetPermission": return Permission.get_permission(inv, *p)
        if m == "EnableAutostart": return inv.return_value(get_variant(False))
        if m == "GetAppState": return inv.return_value(GLib.Variant("(a{sv})", ({},)))
        if m == "NotifyBackground":
            permission = Permission.get_permission(None, "Shell", "Background", p[1])
            if type(permission) == int: return inv.return_value(GLib.Variant("(ua{sv})", (0, {"result": get_variant(permission)})))
            BackgroundPrompt(inv, *p)
            return
        if m == "AcquireDevices":
            UsbPrompt(inv, *p)
            return
        if m == "Close":
            for c in (Request, Session):
                if i.endswith(c.__name__):
                    if inv: inv.return_value(GLib.Variant("()", ()))
                    o = c.get(path)
                    if o and o["cancel"]: o["cancel"]()
                    c.remove(path)
                    return
        if m == "AddNotification":
            app_id, id, notification = p
            if not Notifications.pause: Notification(app=app_id, title=notification.get("title", None), description=notification.get("body", None), display=notification.get("icon", {}))
            return inv.return_value(None) if inv else None
        if m == "RemoveNotification": return inv.return_value(None) if inv else None
        if m == "CreateSession":
            session, response, results, cancel = p[1], 1, {}, None
            if i.endswith("ScreenCast"):
                response = 0 if getattr(ImageCopy, "manager", None) else 1
                if getattr(Niri, "connection", None) and SESSION and getattr(ScreenCast, "iface", None):
                    try:
                        r = Gio.DBusProxy.new_sync(SESSION, Gio.DBusProxyFlags.NONE, None, ScreenCast.iface, DBUS.path(ScreenCast.iface), ScreenCast.iface, None).call_sync("CreateSession", GLib.Variant("(a{sv})", ({},)), Gio.DBusCallFlags.NONE, 5000, None)[0]
                        ScreenCast.niri_sessions[p[1]] = r
                        response = 0
                    except Exception as e: del ScreenCast.iface
                if response == 0:
                    def f():
                        for k in tuple(ScreenCast.sessions.keys()):
                            v = ScreenCast.sessions.get(k, {})
                            if session in v.get("Handles", []): v["Handles"].remove(session)
                            if v and not v.get("Handles", False):
                                p = v.get("Pipeline", False)
                                if p: ImageCopy.destroy_object(p)
                                del ScreenCast.sessions[k]
                    cancel = f
            if response == 0: Session.export(session, cancel)
            return inv.return_value(GLib.Variant("(ua{sv})", (response, results)))
        if m == "SelectSources": return inv.return_value(GLib.Variant("(ua{sv})", (0 if getattr(ImageCopy, "manager", None) or getattr(ScreenCast, "iface", None) else 1, {})))
        if m == "Start": return ScreenCast(inv, p)
        if m == "Screenshot": return Screenshot.do(data=inv or False, interactive=p[-1].get("interactive", False), handle=p[0])
        if m == "PickColor": return Palette.do(data=inv or False, handle=p[0])
        if m in ("OpenFile", "SaveFile", "SaveFiles"): return PortalFileDialog(inv, m, *p)
        if m == "AccessDialog": return AccessDialog(inv, *p)
        if m == "ChooseApplication":
            if p[-1].get("content_type", "") == "application/x-executable":
                f = p[-1].get("uri", "").split("file://", 1)[-1]
                Spawner(f'sh -c "cd \"{get_parent(f)}\" && exec \"./{basename(f)}\""', detach=True)
                return inv.return_value(GLib.Variant("(ua{sv})", (0, {"choice": GLib.Variant("s", "executed"), "activation_token": GLib.Variant("s", p[-1]["activation_token"])})))
            else: return AppChooser(inv, *p)
        if m == "UpdateChoices":
            Apps.update()
            return inv.return_value(None) if inv else None
        if m == "SetWallpaperURI":
            s = p[-1].get("set-on", "")
            t = "lockscreen and background" if s == "both" else s
            Notification(title="Set Wallpaper Request", description=f"{p[1] or 'unspecified'} has asked to set the following URI as a wallpaper of {t}\n{p[3]}")
            return inv.return_value(GLib.Variant("(u)", (1, ))) if inv else None
        if m == "GetUserInformation": return AccountPrompt(inv, *p)
        if m == "ComposeEmail":
            handle, options = p[0], p[-1]
            cc, bcc = options.get("cc", ""), options.get("bcc", "")
            params = [f"cc={','.join(cc)}"] if cc else []
            if bcc: params.append(f"bcc={','.join(bcc)}")
            subject = options.get("subject", "")
            body = options.get("body", "")
            params += [f"subject={GLib.Uri.escape_string(subject)}", f"body={GLib.Uri.escape_string(body)}"]
            attachments = options.get("attachment_fds", "")
            if attachments:
                params += [f"attachment={GLib.Uri.escape_string(a)}" for a in attachments]
            address = options.get("address", "")
            uri = "mailto:" + ",".join(([address] if address else []) + list(options.get("addresses", []))) + "?" + "&".join(params)
            c = AppChooser(handle=handle, function=AppChooser.close_email, uri=uri, content_type="x-scheme-handler/mailto")
            c.i = inv
            return
        if m == "PrepareInstall": return PrepareInstallPrompt(inv, *p)
        if m == "RequestInstallToken": return inv.return_value(GLib.Variant("(ua{sv})", (1, {})))
        if m == "ReadAll":
            d = {}
            p = p[0]
            if GLib.getenv("GSETTINGS") and any(i == "org.gnome.*" for i in p):
                for i in Gio.SettingsSchemaSource.get_default().list_schemas(False)[0]:
                    if i.startswith("org.gnome."):
                        s = Gio.Settings.new(i)
                        d[i] = {}
                        for it in s.get_property("settings-schema").list_keys():
                            d[i][it] = s.get_value(it)
            for i in Settings.list_properties():
                if i.owner_type.pytype == Settings.__class__:
                    v = Settings.do_changed(Settings, i.get_name(), True)
                    if v != None:
                        d.setdefault(v[0], {})
                        d[v[0]][v[1]] = v[2]
            d[Settings.APPEARANCE]["button-placement"] = Portal.handle_dbus(m="Read", p=["", "button-placement"])
            return inv.return_value(GLib.Variant("(a{sa{sv}})", (d,)))
        if m == "Read":
            if p[1] in ("cursor-theme", "gtk-cursor-theme-name"):
                v = get_variant(GLib.getenv("XCURSOR_THEME"))
            elif p[1] in ("cursor-size", "gtk-cursor-theme-size"):
                v = get_variant(GLib.getenv("XCURSOR_SIZE"))
            elif p[1] == "button-placement":
                v = tuple(i.split(",") for i in (Settings.button_layout or "").split(":"))
                if len(v) == 1:
                    v = ([], v[0])
                v = GLib.Variant("(asas)", v)
            else:
                v = Settings.do_changed(Settings, p[1], True)
                if v == None:
                    print("Setting", p, "not found")
                    v = get_variant("")
                else:
                    v = v[2]
            if inv: return inv.return_value(GLib.Variant("(v)", (v,)))
            else: return v
        if m == "Get":
            v = None
            if p[1] == "AvailableTargets":
                v = 1 | 4
            if p[1] == "AvailableSourceTypes":
                v = 1 | 2 | 4
            if p[1] == "AvailableCursorModes":
                v = 1 | 2 | 4
            if p[1] == "SupportedOptions":
                v = {}
            if p[1] == "SupportedLauncherTypes":
                v = 1 | 2
            if i.endswith("Lockdown"):
                v = getattr(Settings, p[1].replace("-", "_"), True)
            if p[1] == "version":
                v = 0
                if p[0].endswith("ScreenCast"):
                    v = 6
                elif p[0].endswith(("PermissionStore", "Settings", "Notification")):
                    v = 2
                elif p[0].endswith("Screenshot"):
                    v = 3
                elif p[0].endswith(("Usb", "DynamicLauncher")):
                    v = 1
            v = GLib.Variant(dbus.interfaces[p[0]]["properties"][p[1]]["type"], v)
            if inv: return inv.return_value(GLib.Variant("(v)", (v,)))
            else: return v
        if m == "GetAll":
            if p[0] in dbus.interfaces and dbus.interfaces[p[0]].get("properties", False):
                s = dict((it, Portal.handle_dbus(dbus, i=i, m="Get", p=(p[0], it))) for it in dbus.interfaces[p[0]]["properties"])
            else:
                s = {}
            if inv: return inv.return_value(GLib.Variant("(a{sv})", (s, )))
            else: return GLib.Variant("a{sv}", s)
        print("Portal:", i, m, p)
        if inv: inv.return_value(None)

register_adapter(dict, json_string)
register_adapter(list, json_string)
register_adapter(tuple, json_string)

App(data=(DesktopApp, LastUsed, Vault, Resource, Permission, DataSetting), info=INFO, activate=nothing, shutdown=App.shutdown, command_line=App.command_line, log=False)

App.default.add_main_option("install-portal", "i", GLib.OptionFlags.NONE, GLib.OptionArg.NONE, "Install Desktop Portal to \"/usr/share/xdg-desktop-portal/portals\"", None)

VALUE = r"(?:#(?:[0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})|rgb\(\s*\d+(?:\.\d+)?\s*,\s*\d+(?:\.\d+)?\s*,\s*\d+(?:\.\d+)?\s*\)|rgba\(\s*\d+(?:\.\d+)?\s*,\s*\d+(?:\.\d+)?\s*,\s*\d+(?:\.\d+)?\s*,\s*(?:0|1|0?\.\d+)\s*\)|hsl\(\s*\d{1,3}(?:\.\d+)?\s*,\s*\d{1,3}(?:\.\d+)?%\s*,\s*\d{1,3}(?:\.\d+)?%\s*\)|hsla\(\s*\d{1,3}(?:\.\d+)?\s*,\s*\d{1,3}(?:\.\d+)?%\s*,\s*\d{1,3}(?:\.\d+)?%\s*,\s*(?:0|1|0?\.\d+)\s*\))"
COLOR = Regex(VALUE)
HAS_COLOR = Regex(rf"^(?:{VALUE}|\[\s*['\"]{VALUE}['\"](?:\s*,\s*['\"]{VALUE}['\"])*\s*\]|\s*{VALUE}(?:\s*,\s*{VALUE})*\s*)$")

APP_CSS = """
.suggested-action,
switch:checked,
scale highlight { background: var(--accent-color); }

background { color: var(--window-fg-color); }
background .clock { font-size: 20px; margin: 16px; }

wallpaper overlay > widget { transition: all 0.4s;}
wallpaper overlay > before { transition: backdrop-filter ease-in-out 0.4s;}
wallpaper.overview overlay > before { backdrop-filter: blur(10px); }

.player { color: white; background: black;}
.player overlay > box { min-height: 34px; padding: 4px; }
.player controls { border-spacing: 6px; padding: 4px; background: linear-gradient(to top, color-mix(in srgb, black 50%, transparent), transparent); }
.player controls box { border-spacing: 6px; }
.player .default { -gtk-icon-transform: scale(0.8); }
.player.maximized .default { -gtk-icon-transform: scale(0.3); }
.player .backward image,
.player .forward image { -gtk-icon-transform: scale(1.2); }
.player controls > box:nth-child(2) > :nth-child(odd) { transform: scale(1.2); }
.player controls > box:nth-child(2) > :nth-child(2) { transform: scale(1.6); margin: 0px 14px 0px 14px; }
.player controls > box:nth-child(2) { padding-bottom: 10px; }
.player overlay > box,
.player controls { opacity: 0; transition: opacity 0.3s; }
.player:hover overlay > box,
.player:hover controls { opacity: 1; }

apps:drop(active) { box-shadow: none; outline: none; }
apps:drop(active) .highlight { outline-width: 2px; outline-offset: -2px; outline-color: color-mix(in srgb, var(--accent-color) 50%, transparent); }
apps overlay > box { border-spacing: 4px; }
apps overlay > box > label { font-size: 42px; font-weight: bold; }
apps overlay > box > label,
apps gridview { border-spacing: 0px 60px; background: none; padding: 40px; border-radius: 22px; margin: 0px; }
apps gridview child { padding: 0px; border-radius: 13px; }
apps gridview desktop-app-item { outline: 0 solid transparent; -gtk-icon-size: 256px; filter: drop-shadow(0 1px 1px rgba(0, 0, 0, 0.3)); color: white; border-radius: 13px; padding: 12px; transition: all 0.2s; }

.appeditor preferencesgroup { padding: 0px 6px 6px 6px; }

.appchooser gridview { padding: 0px 6px 6px 6px; }
.appchooser gridview child { border-radius: 13px; padding: 6px; transition: all 0.2s; filter: drop-shadow(0 1px 1px rgba(0,0,0, 0.3)); }
.appchooser gridview desktop-app-item { -gtk-icon-size: 100px; }

.palette colorbutton:first-child button { border-radius: 15px 15px 0px 0px; }
.palette colorbutton:last-child button { border-radius: 0px 0px 15px 15px; }
.palette headerbar button { color: white; }
.palette.dark headerbar button { color: rgb(0 0 6 / 80%); }
.palette colorbutton colorswatch,
.palette colorbutton button { border-radius: 0px; padding: 0px; border: none; }

keyboard { border-radius: 15px; }
keyboard .key { font-weight: normal; border-radius: 0px; min-width: 4px; min-height: 0px; padding: 12px 14px; }
keyboard .key:focus-within { outline-color: color-mix(in srgb, var(--accent-color) 50%, transparent); outline-width: 2px; outline-offset: -2px; }
keyboard row:first-child .key:first-child { border-radius: 15px 0px 0px 0px; }
keyboard row:first-child .key:last-child { border-radius: 0px 15px 0px 0px; }
keyboard row:last-child .key:first-child { border-radius: 0px 0px 0px 15px; }
keyboard row:last-child .key:last-child { border-radius: 0px 0px 15px 0px; }
keyboard .modifier label,
keyboard nEsc label { font-weight: bold; }
keyboard .key#Esc label { transform: scale(1.25); }

.clipboard colorbutton button,
.clipboard colorbutton colorswatch { border-radius: 0px; padding: 0px; border: none; }
.clipboard masonry view { margin-top: 0px; }
.clipboard flowbox image { -gtk-icon-size: 44px; }
.clipboard .close-button { padding: 0px; min-width: 24px; min-height: 24px; }
.clipboard masonry column > clipboard > button { margin: 6px; opacity: 0; transition: all 0.3s; }
.clipboard masonry column > clipboard:hover > button,
.clipboard masonry column > clipboard:focus-within > button { opacity: 1; }
.clipboard masonry column > clipboard { min-height: 150px; }
.clipboard masonry column > clipboard > scrolledwindow label { padding: 20px; font-size: 20px; font-weight: bold; }

.notifications listview { background: none; border-spacing: 6px; padding: 0px 6px 6px 6px; }
.notifications listview row { padding: 0px; border-radius: 12px; }
.notifications notification { min-height: 82px; padding: 6px 6px 0px 6px; }
.notifications notification > overlay > box > image { margin-bottom: 6px; border-radius: 12px; }
.notifications notification scrolledwindow > viewport > box { padding: 0px 6px 0px 6px; }
.notifications notification .summary { font-size: 18px; }
.notifications notification .close { opacity: 0; transition: opacity 0.3s; min-height: 20px; min-width: 20px; }
.notifications notification:hover .close,
.notifications notification:focus-within .close { opacity: 1; }

.vaults listview,
.controllers listview { background: none; border-spacing: 22px; padding: 0px 22px 22px 22px; }

.vaults preferencesgroup .header > box { border-spacing: 4px; }
.vaults passwords { border-spacing: 8px; }
.vaults master-key { padding: 10px; }

.settings .avatar-edit { margin: 10px; }

.prepare-install .child > box { border-spacing: 10px; }
.prepare-install .child > box > image { filter: drop-shadow(0 1px 1px rgba(0, 0, 0, 0.3)); }

.audio class { min-height: 50px; }
.audio class > listview { background: none; }
.audio class > listview > row:last-child { border: none; }
.audio class > listview > row { padding: 0px; }
.audio class content { border-spacing: 4px; }
.audio class .actions { margin-left: 6px; }
.audio class content > box { padding: 10px 10px 10px 0px; }
.audio class image.icon { -gtk-icon-size: 80px; padding: 8px; }
.audio class volume scale { padding: 8px 0px 0px 0px; }
.audio class content > box > revealer > preferencesgroup { margin-top: 8px; }
"""

PL_ID = INFO["ID"].replace("Shell", "Player")

SHELL_DBUS = {
    INFO["ID"]: {
        "methods": { "Settings": {}, "Controllers": {}, "Audio": {}, "Vaults": {}, "Exit": {}, "Apps": {}, "ColorScheme": {}, "Palette": {}, "Clipboard": {}, "Copy": { "text": { "direction": "in", "type": "s" } }, "Paste": { "text": { "direction": "out", "type": "s" } }, "Keyboard": {}, "Key": { "key": { "direction": "in", "type": "s" }, "hold": { "direction": "in", "type": "b" }, "release": { "direction": "in", "type": "b" } }, "Player": {}, "Notifications": {}, "Screenshot": { "path": { "direction": "out", "type": "s" } }, "ScreenshotArea": { "path": { "direction": "out", "type": "s" } }, "ScreenRecord": {}, "CursorMotion": { "x": { "direction": "in", "type": "d" }, "y": { "direction": "in", "type": "d" } }, "CursorScroll": { "x": { "direction": "in", "type": "d" }, "y": { "direction": "in", "type": "d" } }, "CursorButton": { "key": { "direction": "in", "type": "s" }, "hold": { "direction": "in", "type": "b" }, "release": { "direction": "in", "type": "b" } } },
     },
    PL_ID: {
        "methods": { "Backward": {}, "Forward": {}, "Play": {}, "Pause": {}, "PlayPause": {}, "Shift": {}, "Unshift": {}, "Loop": {}, "Shuffle": {}, "VolumeDown": {}, "VolumeUp": {}, "Next": {}, "Previous": {} }
}}

try:
    SESSION = Gio.bus_get_sync(Gio.BusType.SESSION)
except:
    SESSION = False
try:
    SYSTEM = Gio.bus_get_sync(Gio.BusType.SYSTEM)
except:
    SYSTEM = False

def main():
    Settings()
    Portal()
    Authorize.sync()
    if GLib.getenv("NIRI_SOCKET"): Niri()
    if GLib.getenv("WAYFIRE_SOCKET"): Wayfire()
    Wayland()
    Wallpaper()
    Background()
    Apps()
    Keyboard()
    Pointer()
    ImageCopy()
    Player()
    DBUS(SHELL_DBUS, INFO["ID"], DBUS.path(INFO["ID"]), App.handle_dbus)
    Clipboard.pause = DataSetting["Clipboard Pause"] or False
    App.default.main(css=APP_CSS)

if __name__ == "__main__": main()