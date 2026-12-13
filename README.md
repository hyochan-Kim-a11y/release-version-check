# Release Version Check

Release Version Check is a small command-line tool for maintainers who cut releases from repositories with more than one package manifest. It catches version mismatches before a tag or release goes out.

Run the tool with Python 3.9 or later. It uses the standard library.

```sh
python3 release_version_check.py web/package.json tools/package.json VERSION --tag v1.2.0
```

Pass one or more `package.json` or plain-text `VERSION` files. The tool reads the top-level npm `version` or the single version in the text file, then checks that the values match exactly. The optional tag is compared after removing a leading lowercase `v`.

The command exits with status `0` on a match, `1` on a mismatch, and `2` for invalid input. It prints the source of each conflicting version when they differ.

This is the initial public version. If you find a bug, open an issue with the invocation and a minimal manifest that reproduces it.

Released under the MIT License.
