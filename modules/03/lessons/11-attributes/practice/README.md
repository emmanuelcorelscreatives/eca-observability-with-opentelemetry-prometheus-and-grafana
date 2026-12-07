# Inspect bounded span attributes

Use an isolated Python3.10+ environment with `opentelemetry-sdk==1.45.1`, or the compatible lesson8 environment. Run the clean `attributes_demo.py` here, not its prose-wrapped handout:

```sh
python3 attributes_demo.py
```

Three console-exported spans named `inventory.reserve` should have resource `service.name=inventory-service`:

| Input case | app.inventory.source | app.inventory.result | app.inventory.is_retry |
|---|---|---|---|
| Database, out of stock | database | out_of_stock | false |
| Cache, available | cache | available | true |
| Unexpected source and result | other | other | false |

The supplied mapping prevents arbitrary source/result strings becoming attribute values. Unexpected raw strings should not appear in the exported attributes. The fixed span name and controlled vocabulary do not constitute a full privacy or cardinality audit: validate inputs at actual application boundaries, especially the retry boolean, and do not add customer identifiers, secrets or free-text errors as dimensions. The snippet's callers supply valid booleans; it is not a general schema validator.

Span IDs/timestamps vary; do not compare them to fixed examples or mistake generated IDs for business keys. This actual local console-export check used synthetic calls; it did not reserve inventory, send telemetry to a collector, or prove a production trace/privacy policy.
