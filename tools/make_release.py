"""Builds the FOMOD installer zip of Scrolling Speed 2026.

  fomod/info.xml, fomod/ModuleConfig.xml
  new/SKSE/Plugins/ScrollingSpeed2026.dll     Skyrim SE/AE 1.6.1170 and newer (including 1.7.x)
  older/SKSE/Plugins/ScrollingSpeed2026.dll   Skyrim VR and 1.6.1130 and older
  README.md, LICENSE.txt, NOTICE.txt

Usage: python tools/make_release.py <version>
"""
import os
import sys
import zipfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "release")
version = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

INFO = f"""<?xml version="1.0" encoding="UTF-8"?>
<fomod>
  <Name>Scrolling Speed 2026</Name>
  <Author>CageTV (idea: Scrolling Speed by SirArindel)</Author>
  <Version>{version}</Version>
  <Website>https://github.com/CageTV/Scrolling_Speed_2026</Website>
  <Description>Mouse-wheel run, walk and ride speed. A pure SKSE plugin: no plugin file, no Papyrus.</Description>
</fomod>
"""

CONFIG = """<?xml version="1.0" encoding="UTF-8"?>
<config xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="http://qconsulting.ca/fo3/ModConfig5.0.xsd">
  <moduleName>Scrolling Speed 2026</moduleName>
  <requiredInstallFiles>
    <file source="README.md" destination="Scrolling Speed 2026 README.md"/>
    <file source="LICENSE.txt" destination="Scrolling Speed 2026 LICENSE.txt"/>
    <file source="NOTICE.txt" destination="Scrolling Speed 2026 NOTICE.txt"/>
  </requiredInstallFiles>
  <installSteps order="Explicit">
    <installStep name="Game version">
      <optionalFileGroups order="Explicit">
        <group name="ScrollingSpeed2026.dll" type="SelectExactlyOne">
          <plugins order="Explicit">
            <plugin name="New (Skyrim 1.6.1170 and newer)">
              <description>The new build. Works on Skyrim SE/AE 1.6.1170 and on every later version, including 1.7.x. Pre-selected when the installer sees 1.6.1170 or newer.</description>
              <files><folder source="new" destination=""/></files>
              <typeDescriptor><dependencyType><defaultType name="Optional"/><patterns>
                <pattern><dependencies><gameDependency version="1.6.1170.0"/></dependencies><type name="Recommended"/></pattern>
              </patterns></dependencyType></typeDescriptor>
            </plugin>
            <plugin name="Older (Skyrim VR and 1.6.1130 and older)">
              <description>The older build, for Skyrim VR and SE/AE 1.6.1130 and older. It has not been tested on Skyrim VR, where the mouse wheel may not be available. On 1.6.1170 either build works.</description>
              <files><folder source="older" destination=""/></files>
              <typeDescriptor><dependencyType><defaultType name="Optional"/><patterns>
                <pattern><dependencies><gameDependency version="1.6.1170.0"/></dependencies><type name="Optional"/></pattern>
              </patterns></dependencyType></typeDescriptor>
            </plugin>
          </plugins>
        </group>
      </optionalFileGroups>
    </installStep>
  </installSteps>
</config>
"""

path = os.path.join(OUT, f"ScrollingSpeed2026-{version}.zip")
if os.path.exists(path):
    os.remove(path)
with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("fomod/info.xml", INFO)
    z.writestr("fomod/ModuleConfig.xml", CONFIG)
    for f in ("README.md", "LICENSE.txt", "NOTICE.txt"):
        z.write(os.path.join(HERE, f), f)
    for build in ("new", "older"):
        z.write(os.path.join(HERE, "dll", build, "SKSE", "Plugins", "ScrollingSpeed2026.dll"), f"{build}/SKSE/Plugins/ScrollingSpeed2026.dll")
print(path, os.path.getsize(path) // 1024, "KB")
with zipfile.ZipFile(path) as z:
    for n in z.namelist():
        print("  ", n)
