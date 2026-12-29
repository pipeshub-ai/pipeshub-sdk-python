# Check

`{kind: file, path, format?}` (format one of json, csv, pdf, docx, xlsx, pptx, png, jpeg, zip, text),
`{kind: json_schema, path, schema}`, `{kind: citations}`, or `{kind: command, argv, timeoutS?}`.
Paths are relative to the run's workspace and may not contain `.` or `..` segments.



## Fields

| Field                                                      | Type                                                       | Required                                                   | Description                                                |
| ---------------------------------------------------------- | ---------------------------------------------------------- | ---------------------------------------------------------- | ---------------------------------------------------------- |
| `kind`                                                     | [models.RunVerifyGateKind](../models/runverifygatekind.md) | :heavy_check_mark:                                         | N/A                                                        |