"""Minimal Avro container reader, enough for the H01 synapse export.

usage: python3 -I avro_read.py shard.avro [max_records]

The H01 synapse shards are Avro object container files with codec `null`
(uncompressed), so no third-party library is needed and this repo keeps its
no-dependency rule. The decoder is driven by the schema in the file header
rather than by hand-coded field offsets: the record has forty-odd nested
fields and guessing their order would mis-parse silently.

Prints pre/post neuron ids so the output can be checked by eye against the
dataset's own browser.
"""
import json
import struct
import sys


class Reader:
    def __init__(self, buf, pos=0):
        self.b = buf
        self.i = pos

    def long(self):
        shift = 0
        result = 0
        while True:
            c = self.b[self.i]
            self.i += 1
            result |= (c & 0x7F) << shift
            if not (c & 0x80):
                break
            shift += 7
        return (result >> 1) ^ -(result & 1)      # zigzag

    def bytes_(self):
        n = self.long()
        v = bytes(self.b[self.i:self.i + n])
        self.i += n
        return v

    def string(self):
        return bytes(self.bytes_()).decode("utf-8", "replace")

    def double(self):
        v = struct.unpack_from("<d", self.b, self.i)[0]
        self.i += 8
        return v

    def float_(self):
        v = struct.unpack_from("<f", self.b, self.i)[0]
        self.i += 4
        return v

    def skip(self, n):
        self.i += n


def decode(r, schema, named):
    """Decode one value of `schema`. `named` maps already-seen record names."""
    if isinstance(schema, list):                   # union
        return decode(r, schema[r.long()], named)
    if isinstance(schema, str):
        if schema == "null":
            return None
        if schema == "boolean":
            v = r.b[r.i]; r.i += 1; return bool(v)
        if schema in ("int", "long"):
            return r.long()
        if schema == "float":
            return r.float_()
        if schema == "double":
            return r.double()
        if schema in ("bytes", "string"):
            return r.string() if schema == "string" else r.bytes_()
        if schema in named:
            return decode(r, named[schema], named)
        raise ValueError("unknown schema name: " + schema)
    t = schema["type"]
    if t == "record":
        full = schema.get("name")
        if schema.get("namespace"):
            full = schema["namespace"] + "." + full
        named[full] = schema
        named[schema["name"]] = schema
        return {f["name"]: decode(r, f["type"], named) for f in schema["fields"]}
    if t == "enum":
        named[schema["name"]] = schema
        return schema["symbols"][r.long()]
    if t == "fixed":
        named[schema["name"]] = schema
        v = r.b[r.i:r.i + schema["size"]]; r.i += schema["size"]; return v
    if t == "array":
        out = []
        while True:
            n = r.long()
            if n == 0:
                break
            if n < 0:
                n = -n; r.long()                   # byte size, ignored
            out.extend(decode(r, schema["items"], named) for _ in range(n))
        return out
    if t == "map":
        out = {}
        while True:
            n = r.long()
            if n == 0:
                break
            if n < 0:
                n = -n; r.long()
            for _ in range(n):
                out[r.string()] = decode(r, schema["values"], named)
        return out
    return decode(r, t, named)


def records(path, limit=None):
    """Yield decoded records from an Avro container file."""
    buf = memoryview(open(path, "rb").read())
    if bytes(buf[:4]) != b"Obj\x01":
        raise ValueError("not an Avro container file")
    r = Reader(buf, 4)
    meta = {}
    while True:
        n = r.long()
        if n == 0:
            break
        if n < 0:
            n = -n; r.long()
        for _ in range(n):
            k = r.string()
            meta[k] = r.bytes_()
    codec = meta.get("avro.codec", b"null").decode()
    if codec != "null":
        raise ValueError("unsupported codec: " + codec)
    schema = json.loads(meta["avro.schema"].decode())
    r.skip(16)                                     # sync marker
    named = {}
    seen = 0
    total = len(buf)
    while r.i < total:
        count = r.long()
        r.long()                                   # block byte size
        for _ in range(count):
            yield decode(r, schema, named)
            seen += 1
            if limit and seen >= limit:
                return
        r.skip(16)                                 # sync


if __name__ == "__main__":
    path = sys.argv[1]
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    for i, rec in enumerate(records(path, limit)):
        pre = (rec.get("pre_synaptic_site") or {}).get("neuron_id")
        post = (rec.get("post_synaptic_partner") or {}).get("neuron_id")
        print(f"  {i}: pre={pre} post={post} type={rec.get('type')} "
              f"conf={rec.get('confidence')}")
