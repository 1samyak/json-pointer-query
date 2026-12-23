# JSON Pointer query

A JSON key containing a slash or tilde can be ambiguous if you split a query string yourself. JSON Pointer (RFC 6901) defines an escaping convention and a straightforward way to identify exactly one value. This utility implements that lookup with a local CLI and a Python function.

## Example

Python 3.10+, no dependencies:

```sh
printf '%s\n' '{"a/b":{"~":true},"items":[{"name":"demo"}]}' | python pointer.py /a~1b/~0
```

```text
true
```

To query a file, use `python pointer.py /items/0/name --file document.json`. The CLI example above uses `~1` for `/` and `~0` for `~`. An empty pointer selects the whole document; `/` selects an empty-key object member. Only canonical nonnegative array indices are accepted. Missing members, malformed escapes and traversal through scalars raise errors. This is lookup, not JSON Patch, relative pointers or URI-fragment pointer syntax. The selected value is printed; use only data you may expose on stdout.

Reference: [RFC 6901](https://www.rfc-editor.org/rfc/rfc6901).

```sh
python -m unittest -v
```

MIT.
