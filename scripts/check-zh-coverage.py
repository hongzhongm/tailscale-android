#!/usr/bin/env python3
"""Report strings that exist in values/strings.xml but are missing from values-zh-rCN."""
import sys
import xml.etree.ElementTree as ET

BASE = "android/src/main/res/values/strings.xml"
ZH = "android/src/main/res/values-zh-rCN/strings.xml"


def load(path):
    return {
        s.get("name"): s
        for s in ET.parse(path).getroot().findall("string")
    }


def main():
    en = {k: v for k, v in load(BASE).items() if v.get("translatable") != "false"}
    zh = load(ZH)
    missing = sorted(set(en) - set(zh))
    extra = sorted(set(zh) - set(en))
    if extra:
        print("翻译文件里有 %d 条上游已不存在的键: %s" % (len(extra), ", ".join(extra[:20])))
    if missing:
        print("缺少译文 %d 条: %s" % (len(missing), ", ".join(missing[:30])))
        return 1
    print("译文完整: %d / %d" % (len(zh), len(en)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
