#!/usr/bin/env python3
"""
Helper para captura en GNOME Wayland vía xdg-desktop-portal.
Ejecutar con el Python del SISTEMA (tiene python3-dbus/python3-gi):
  /usr/bin/python3 wayland_portal_screenshot.py /tmp/salida.png
Sale 0 y escribe la imagen en el path, o 1 y mensaje en stderr.
"""
import sys
import time

def main():
	if len(sys.argv) < 2:
		sys.stderr.write("Uso: wayland_portal_screenshot.py <ruta_salida.png>\n")
		sys.exit(1)
	out_path = sys.argv[1]
	try:
		import dbus
		from dbus.mainloop.glib import DBusGMainLoop
		from gi.repository import GLib
	except ImportError as e:
		sys.stderr.write("Faltan dependencias del sistema: sudo apt install python3-gi python3-dbus\n" + str(e) + "\n")
		sys.exit(1)
	import re
	import shutil

	result = [None]  # [out_path] or [None, error_msg]

	def on_response(response, results):
		if response != 0:
			result[0] = (None, "portal error " + str(response))
			loop.quit()
			return
		try:
			uri = results.get("uri", "") if hasattr(results, "get") else ""
			uri = str(uri)
		except Exception:
			uri = ""
		if not uri:
			result[0] = (None, "portal no devolvió uri")
			loop.quit()
			return
		try:
			from urllib.parse import urlparse
			path = urlparse(uri).path
			shutil.copy2(path, out_path)
			result[0] = out_path
		except Exception as e:
			result[0] = (None, str(e))
		loop.quit()

	try:
		DBusGMainLoop(set_as_default=True)
		bus = dbus.SessionBus()
		portal = bus.get_object("org.freedesktop.portal.Desktop", "/org/freedesktop/portal/desktop")
		sender = re.sub(r"\.", "_", bus.get_unique_name().lstrip(":"))
		token = "stockpiler_" + str(int(time.time() * 1000))
		req_path = f"/org/freedesktop/portal/desktop/request/{sender}/{token}"
		bus.add_signal_receiver(
			on_response,
			"Response",
			"org.freedesktop.portal.Request",
			"org.freedesktop.portal.Desktop",
			req_path,
		)
		options = dbus.Dictionary({"handle_token": token, "interactive": dbus.Boolean(False)}, signature="sv")
		portal.Screenshot("", options, dbus_interface="org.freedesktop.portal.Screenshot")
		loop = GLib.MainLoop()
		def timeout_quit():
			if result[0] is None:
				result[0] = (None, "timeout")
			loop.quit()
			return False
		GLib.timeout_add_seconds(12, timeout_quit)
		loop.run()
	except dbus.exceptions.DBusException as e:
		sys.stderr.write("D-Bus: " + str(e) + "\n")
		sys.exit(1)
	except Exception as e:
		sys.stderr.write(str(e) + "\n")
		sys.exit(1)

	if result[0] is None:
		sys.stderr.write("Portal no respondió.\n")
		sys.exit(1)
	if isinstance(result[0], tuple):
		sys.stderr.write(result[0][1] + "\n")
		sys.exit(1)
	sys.exit(0)

if __name__ == "__main__":
	main()
