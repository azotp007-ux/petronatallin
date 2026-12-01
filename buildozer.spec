[app]
title = Petronatallin
package.name = petronatallin
package.domain = org.petronatallin
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/icon.png

[buildozer]
log_level = 2
warn_on_root = 1
p4a.branch = develop
requirements = python3==3.10.12,kivy==2.3.0,hostpython3==3.10.12