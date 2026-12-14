# Ghidra - first steps

Notes from a weekend of poking at a stripped binary.

## workflow
1. Import, let auto-analysis finish. Resist the urge to skip it.
2. Start from `entry`, then find `main` via the Functions window.
3. Follow strings: Window > Defined Strings, xref each interesting one.
4. Rename everything. A binary you can read is a binary you can understand.
5. Note calling conventions: x64 = first args in rcx/rdx/r8/r9.

## tips
- `L` to retype a variable (undefined4 -> int)
- `Ctrl+Shift+G` to go to address
- decompiler pane: force re-decompile after retyping
- watch for `__security_check_cookie` - MSVC gives away stack layout
- compare binaries in Ghidra's Version Tracking tool when patching is suspected

## next
- practice on crackmes.one, start with the 1-star ones
- read: Practical Malware Analysis, ch. 5-6
