#!/usr/bin/env python3
"""DAF Browser Phase 1 — branding strings for chrome/app/chromium_strings.grd.

Reads the authentic Chromium 147 chrome/app/chromium_strings.grd and
applies ONLY the decided DAF branding replacements, inside the named
<message> blocks listed below. Every rule asserts how many blocks it
matches; the script aborts (non-zero exit, no output file) if any rule
matches a different count. Chrome-for-Testing <then> branches, the
Android duplicate of the sign-out bookmarks string, ChromiumOS strings,
Terms strings, placeholders and desc attributes are never touched.

The input MUST be exactly Chromium 147.0.7727.101 (the version the
staged build fetches). Verified 8 Dec 2026: this script run on the
authentic 147.0.7727.101 file reproduces work/stage/chrome/app/
chromium_strings.grd byte-for-byte. Do not run it against a different
147.x or main-tip file — the patch it produces is version-specific.

Usage: python3 brand_strings.py <input.grd> <output.grd>
"""
import re
import sys

# Each rule: (message name, selector, expected block count)
# selector: ('contains', text) | ('endswith', text) | ('authors',) —
#   'contains': block body contains text
#   'endswith': stripped body ends with text
#   'authors': block body contains 'The Chromium Authors'
RULES = [
    ("IDS_PRODUCT_NAME", ("contains", "Chromium"), 1),
    ("IDS_SHORT_PRODUCT_NAME", ("contains", "Chromium"), 1),
    ("IDS_PRODUCT_DESCRIPTION", ("contains", "Chromium"), 1),
    ("IDS_WELCOME_TO_CHROME", ("contains", "Chromium"), 1),
    ("IDS_FIRST_RUN_DIALOG_WINDOW_TITLE", ("contains", "Chromium"), 1),
    ("IDS_TASK_MANAGER_TITLE", ("contains", "Chromium"), 1),
    ("IDS_SESSION_CRASHED_VIEW_UMA_OPTIN", ("contains", "Chromium"), 1),
    # Desktop ($1) variant only; the Android (%1$s) duplicate stays.
    ("IDS_CHROME_SIGNOUT_CONFIRMATION_PROMPT_TOO_MANY_BOOKMARKS_BODY",
     ("contains", "$1<ex>100,000</ex>"), 1),
    ("IDS_RESET_PROFILE_SETTINGS_EXPLANATION_IN_BULLET_POINTS",
     ("contains", "Chromium"), 1),
    # Non-ChromeOS <else> branch only; ChromeOS 'Chromium - $1' stays.
    ("IDS_BROWSER_WINDOW_TITLE_FORMAT", ("endswith", "- Chromium"), 1),
    ("IDS_CAPTIVE_PORTAL_BROWSER_WINDOW_TITLE_FORMAT",
     ("endswith", "- Chromium"), 1),
    ("IDS_ACCESSIBLE_BROWSER_WINDOW_TITLE_FORMAT",
     ("endswith", "- Chromium"), 1),
    # <else> branch only ('The Chromium Authors'); the testing <then>
    # branch says 'Google LLC' and is left alone.
    ("IDS_ABOUT_VERSION_COMPANY_NAME", ("authors",), 1),
    ("IDS_ABOUT_VERSION_COPYRIGHT", ("authors",), 1),
    ("IDS_ACCNAME_APP", ("contains", "Chromium"), 1),
    ("IDS_BROWSER_HUNGBROWSER_MESSAGE", ("contains", "Chromium"), 1),
    ("IDS_COULDNT_STARTUP_PROFILE_ERROR", ("contains", "Chromium"), 1),
    ("IDS_BROWSER_SHARING_CLICK_TO_CALL_DIALOG_HELP_TEXT_NO_DEVICES",
     ("contains", "Chromium"), 1),
    ("IDS_BROWSER_SHARING_CLICK_TO_CALL_DIALOG_HELP_TEXT_NO_DEVICES_ORIGIN",
     ("contains", "Chromium"), 1),
    ("IDS_BROWSER_SHARING_ERROR_DIALOG_TEXT_DEVICE_NOT_FOUND",
     ("contains", "Chromium"), 1),
    ("IDS_UNINSTALL_CLOSE_APP", ("contains", "Chromium"), 1),
    ("IDS_UNINSTALL_VERIFY", ("contains", "Chromium"), 1),
    ("IDS_UNINSTALL_CHROME", ("contains", "Chromium"), 1),
    ("IDS_FR_CUSTOMIZE_DEFAULT_BROWSER", ("contains", "Chromium"), 1),
    ("IDS_DEFAULT_BROWSER_CHANGED_MESSAGE", ("contains", "Chromium"), 1),
    ("IDS_STATUS_TRAY_KEEP_CHROME_RUNNING_IN_BACKGROUND",
     ("contains", "Chromium"), 2),  # titlecase + lowercase variants
    ("IDS_STATUS_TRAY_KEEP_CHROME_RUNNING_IN_BACKGROUND_SETTING",
     ("contains", "Chromium"), 2),  # titlecase + lowercase variants
    ("IDS_CANT_WRITE_USER_DIRECTORY_SUMMARY", ("contains", "Chromium"), 1),
    ("IDS_PROFILE_TOO_NEW_ERROR", ("contains", "Chromium"), 1),
    ("IDS_PREFERENCES_CORRUPT_ERROR", ("contains", "Chromium"), 1),
    ("IDS_DESKTOP_SHORTCUT_COMMENT", ("contains", "Chromium"), 1),
    ("IDS_PASSWORD_MANAGER_ONBOARDING_DETAILS_C",
     ("contains", "Chromium"), 1),
    ("IDS_PASSWORD_MANAGER_TITLE_BRAND", ("contains", "Chromium"), 1),
    ("IDS_PASSWORD_MANAGER_IMPORT_DIALOG_TITLE",
     ("contains", "Chromium"), 1),
    ("IDS_PASSWORD_MANAGER_EXPORT_DIALOG_TITLE",
     ("contains", "Chromium"), 1),
    ("IDS_PASSWORDS_AUTHENTICATION_PROMPT_PREFIX",
     ("contains", "Chromium"), 1),
    ("IDS_PASSWORDS_PAGE_AUTHENTICATION_PROMPT",
     ("contains", "Chromium"), 1),
    ("IDS_PASSWORDS_PAGE_COPY_AUTHENTICATION_PROMPT",
     ("contains", "Chromium"), 1),
    ("IDS_PASSWORDS_PAGE_EDIT_AUTHENTICATION_PROMPT",
     ("contains", "Chromium"), 1),
    ("IDS_PASSWORDS_PAGE_EXPORT_AUTHENTICATION_PROMPT",
     ("contains", "Chromium"), 1),
    ("IDS_PASSWORDS_PAGE_DELETE_ALL_DATA_AUTHENTICATION_PROMPT",
     ("contains", "Chromium"), 1),
    ("IDS_PASSWORDS_PAGE_IMPORT_AUTHENTICATION_PROMPT",
     ("contains", "Chromium"), 1),
    ("IDS_INSTALL_HIGHER_VERSION", ("contains", "Chromium"), 1),
    ("IDS_INSTALL_FAILED", ("contains", "Chromium"), 1),
    ("IDS_SAME_VERSION_REPAIR_FAILED", ("contains", "Chromium"), 1),
    ("IDS_INSTALL_OS_NOT_SUPPORTED", ("contains", "Chromium"), 1),
    ("IDS_INSTALL_OS_ERROR", ("contains", "Chromium"), 1),
    ("IDS_INSTALL_SINGLETON_ACQUISITION_FAILED",
     ("contains", "Chromium"), 1),
    ("IDS_INSTALL_UNCOMPRESSION_FAILED", ("contains", "Chromium"), 1),
    ("IDS_INSTALL_INVALID_ARCHIVE", ("contains", "Chromium"), 1),
    ("IDS_INSTALL_EXISTING_VERSION_LAUNCHED", ("contains", "Chromium"), 1),
    ("IDS_ELEVATION_SERVICE_DESCRIPTION", ("contains", "Chromium"), 1),
    ("IDS_TRACING_SERVICE_DESCRIPTION", ("contains", "Chromium"), 1),
    ("IDS_DEFAULT_SEARCH_ENGINE_RESET_NOTIFICATION_BODY",
     ("contains", "Chromium"), 1),
    ("IDS_WIN_XP_VISTA_OBSOLETE", ("contains", "Chromium"), 1),
    ("IDS_WIN_7_OBSOLETE", ("contains", "Chromium"), 1),
    ("IDS_WIN_8_OBSOLETE", ("contains", "Chromium"), 1),
    ("IDS_WIN_8_1_OBSOLETE", ("contains", "Chromium"), 1),
]

MSG_RE = re.compile(
    r'(<message name="([^"]+)"[^>]*>)(.*?)'
    r'(</message>)', re.S)


def select(body, selector):
    kind = selector[0]
    if kind == "contains":
        return selector[1] in body
    if kind == "endswith":
        return body.strip().endswith(selector[1])
    if kind == "authors":
        return "The Chromium Authors" in body
    raise ValueError("bad selector %r" % (selector,))


def rebrand(body, selector):
    if selector[0] == "authors":
        return body.replace("The Chromium Authors", "HyperDAF")
    return re.sub(r"\bChromium\b", "DAF Browser", body)


def main():
    src, dst = sys.argv[1], sys.argv[2]
    text = open(src, encoding="utf-8").read()

    blocks = list(MSG_RE.finditer(text))
    by_name = {}
    for m in blocks:
        by_name.setdefault(m.group(2), []).append(m)

    # Apply rules; work on a list of (start, end, new_text) edits.
    edits = []
    for name, selector, expected in RULES:
        matches = [m for m in by_name.get(name, [])
                   if select(m.group(3), selector)]
        if len(matches) != expected:
            sys.exit("RULE FAILED: %s selector %r: expected %d blocks, "
                     "found %d" % (name, selector, expected, len(matches)))
        for m in matches:
            new_body = rebrand(m.group(3), selector)
            if new_body == m.group(3):
                sys.exit("RULE FAILED: %s: body unchanged" % name)
            edits.append((m.start(3), m.end(3), new_body))

    # Apply edits from the end so offsets stay valid.
    for start, end, new_body in sorted(edits, reverse=True):
        text = text[:start] + new_body + text[end:]

    # Safety: no rule may have touched a Chrome-for-Testing <then> branch.
    assert "Google Chrome for Testing" in text
    assert "Chrome for Testing" in text
    # Safety: the Android sign-out duplicate must be untouched.
    assert "%1$s<ex>100,000</ex>" in text
    # Safety: ChromiumOS strings must be untouched.
    assert "ChromiumOS" in text
    # Safety: no 'Chromium' may remain inside a rebranded block.
    for name, selector, _ in RULES:
        for m in MSG_RE.finditer(text):
            if m.group(2) == name and select(m.group(3), selector):
                assert "Chromium" not in m.group(3), \
                    "leftover Chromium in %s" % name

    open(dst, "w", encoding="utf-8").write(text)
    print("branded %d message blocks in %d rules" %
          (len(edits), len(RULES)))


if __name__ == "__main__":
    main()
