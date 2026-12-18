# Learning sequence

Use positions for order, IDs for persistence. Read prerequisites transitively. A gated concept can be studied as a design topic but cannot release live practice until its environment is verified. Earlier dependent knowledge may be supplied by a separately approved lab. No later concept is a hidden requirement.

| Module | Positions | Concepts | Directly supported | Individual slots | Total slots in wave |
|---|---|---:|---:|---:|---:|
| 01 · Foundations and retrieval | 1–29 | 29 | 29 | 696 | 1,856 |
| 02 · Predicates and logic | 30–62 | 33 | 33 | 1,032 | 2,432 |
| 03 · Types and decisions | 63–91 | 29 | 27 | 916 | 2,316 |
| 04 · Text processing | 92–136 | 45 | 41 | 1,212 | 3,332 |
| 05 · Numeric computation | 137–168 | 32 | 32 | 648 | 2,008 |
| 06 · Time and calendars | 169–205 | 37 | 37 | 960 | 2,560 |
| 07 · Grouped analysis | 206–238 | 33 | 27 | 1,088 | 2,488 |
| 08 · Relationships and sets | 239–273 | 35 | 32 | 1,348 | 3,068 |
| 09 · Windows and advanced shapes | 274–311 | 38 | 35 | 1,484 | 3,084 |
| 10 · Data modeling and DDL | 312–349 | 38 | 7 | 1,316 | 3,036 |
| 11 · Mutations and working sets | 350–377 | 28 | 13 | 1,012 | 2,332 |
| 12 · Programmability | 378–424 | 47 | 0 | 1,332 | 3,532 |
| 13 · Concurrency | 425–453 | 29 | 0 | 1,104 | 2,464 |
| 14 · Documents and specialized types | 454–510 | 57 | 27 | 1,956 | 4,316 |
| 15 · Catalog and runtime introspection | 511–595 | 85 | 66 | 1,392 | 5,152 |
| 16 · Physical design | 596–632 | 37 | 0 | 1,444 | 3,084 |
| 17 · Execution and optimization | 633–682 | 50 | 0 | 2,000 | 4,160 |
| 18 · Security and governance | 683–720 | 38 | 17 | 1,068 | 2,788 |
| 19 · Reliability and administration | 721–754 | 34 | 0 | 1,300 | 2,700 |
| 20 · Data engineering | 755–796 | 42 | 8 | 1,664 | 3,544 |
| 21 · Business intelligence | 797–829 | 33 | 21 | 1,320 | 2,720 |
| 22 · Applied statistics and data science | 830–863 | 34 | 27 | 1,360 | 3,080 |

After each position, take the individual set and then all due cumulative sets in increasing scope. The manifest is sorted by release position. End-of-module integration comes before adjacent-module transfer and spaced recall. The last wave adds six enterprise portfolios outside the table.

Revision reuses the previous module with new anchors from the current module. At lags 3, 7 and 15 modules it adds representative earlier anchors. The final revision also covers the graduating module. Rotate business contexts and require synthesis, not replay.

## Enterprise wave

- F-03 · Fulfillment and service
- F-01 · Commercial close
- F-02 · Lifecycle and marketing
- F-04 · Decision quality
- F-05 · Operational resilience
- F-06 · Enterprise reporting

## 01 · Foundations and retrieval


### Orientation

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 1 | TS-ENGINE | Relational database engine | Distinguish a persistent database from its client and instance | 12 | ready |
| 2 | TS-CONTEXT | Database context | Verify database identity and access mode before work | 12 | ready |
| 3 | TS-SCHEMA | Schemas and identifiers | Resolve qualified names and delimited identifiers | 20 | ready |
| 4 | TS-GRAIN | Rows and table grain | State what one record represents | 20 | ready |
| 5 | TS-COLUMN | Columns and domains | Relate attributes to allowed types and nullability | 20 | ready |
| 6 | TS-KEY | Row identity | Identify a stable key and repeated descriptive values | 24 | ready |
| 7 | TS-RELATION | Referential relationships | Trace parent and child cardinality in metadata | 24 | ready |
| 8 | TS-NOTATION | T-SQL comments and statement terminators | Recognize statement boundaries and comments | 12 | ready |
| 9 | TS-NAMES | Multipart object names | Separate server, database, schema and object scope | 16 | ready |

### Result shape

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 10 | TS-SELECT | SELECT | Distinguish scalar output and tabular results | 16 | ready |
| 11 | TS-LITERAL | Literal values | Distinguish text, Unicode and numeric constants | 20 | ready |
| 12 | TS-SOURCE | FROM | Identify the source and scope of a table reference | 16 | ready |
| 13 | TS-PROJECT | Column selection | Control returned fields and their sequence | 24 | ready |
| 14 | TS-ALIAS | Column aliases | Name output expressions without renaming stored columns | 20 | ready |
| 15 | TS-TA | Table aliases | Resolve qualified columns within a source scope | 16 | ready |
| 16 | TS-DISTINCT | DISTINCT | Define uniqueness across the projected tuple | 40 | ready |
| 17 | TS-ORDER | ORDER BY | Specify sort direction and preserve result order | 40 | ready |
| 18 | TS-TIES | Deterministic tie breaking | Complete a sort key with stable identity | 40 | ready |
| 19 | TS-TOP | TOP | Bound ordered row counts and percentages | 40 | ready |
| 20 | TS-WITHTIES | TOP WITH TIES | Include all boundary peers | 24 | ready |
| 21 | TS-PAGE | OFFSET and FETCH | Define stable ordered page slices | 40 | ready |

### Scalar expressions

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 22 | TS-EXPR | Scalar expressions | Predict output type and per-row evaluation | 24 | ready |
| 23 | TS-ARITH | Arithmetic precedence | Control multiplication and addition grouping | 24 | ready |
| 24 | TS-ADD | Addition | Distinguish numeric addition from string concatenation | 20 | ready |
| 25 | TS-SUBTRACT | Subtraction | Track signed monetary differences | 20 | ready |
| 26 | TS-MULTIPLY | Multiplication | Extend unit prices to quantities | 40 | ready |
| 27 | TS-DIVIDE | Division | Preserve fractional results and detect zero divisors | 40 | ready |
| 28 | TS-MOD | Modulo | Interpret remainders for cyclic assignment | 20 | ready |
| 29 | TS-UNARY | Unary signs | Distinguish negation from subtraction | 12 | ready |

Exit sets · A-2018895bb8952e

## 02 · Predicates and logic


### Row selection

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 30 | TS-WHERE | WHERE | Restrict rows using predicates | 40 | ready |
| 31 | TS-EQ | Equality | Match exact domain values | 40 | ready |
| 32 | TS-NE | Inequality | Exclude a specific known value | 40 | ready |
| 33 | TS-GT | Greater than | Model exclusive lower thresholds | 16 | ready |
| 34 | TS-GE | Greater than or equal | Model inclusive lower thresholds | 16 | ready |
| 35 | TS-LT | Less than | Model exclusive upper limits | 16 | ready |
| 36 | TS-LE | Less than or equal | Model inclusive upper limits | 16 | ready |
| 37 | TS-AND | AND | Require simultaneous conditions | 40 | ready |
| 38 | TS-OR | OR | Accept alternative conditions | 40 | ready |
| 39 | TS-NOT | NOT | Negate a complete predicate | 40 | ready |
| 40 | TS-LOGIC | Logical precedence | Separate conjunction and disjunction scopes | 40 | ready |
| 41 | TS-DEMORGAN | De Morgan transformations | Preserve logical equivalence under negation | 24 | ready |
| 42 | TS-BETWEEN | BETWEEN | Test inclusive intervals | 40 | ready |
| 43 | TS-OUTSIDE | NOT BETWEEN | Express the complement of a closed interval | 20 | ready |
| 44 | TS-IN | IN | Model finite membership | 40 | ready |

### Missing information

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 45 | TS-NULL | NULL semantics | Separate unknown from zero and empty strings | 20 | ready |
| 46 | TS-ISNULLPRED | IS NULL | Identify missing values explicitly | 20 | ready |
| 47 | TS-NOTNULL | IS NOT NULL | Separate present values from missing values | 20 | ready |
| 48 | TS-UNKNOWN | Three-valued logic | Predict TRUE FALSE UNKNOWN across compounds | 40 | ready |
| 49 | TS-NULLMATH | NULL propagation | Trace unknown scalar operands | 40 | ready |
| 50 | TS-NOTIN | NOT IN | Account for nullable list members and probes | 40 | ready |
| 51 | TS-NULLSAFE | IS DISTINCT FROM | Compare nullable values with two outcomes | 40 | ready |
| 52 | TS-NULLEQ | IS NOT DISTINCT FROM | Match equal or jointly missing values | 20 | ready |

### Pattern matching

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 53 | TS-LIKE | LIKE | Match variable-length patterns | 40 | ready |
| 54 | TS-NOTLIKE | NOT LIKE | Exclude matching patterns with defined missing-value policy | 40 | ready |
| 55 | TS-WILD | Single-character wildcards | Control fixed-position matching | 20 | ready |
| 56 | TS-BRACKET | Bracket classes and ranges | Constrain individual positions using sets and complements | 24 | ready |
| 57 | TS-ESCAPE | ESCAPE | Match literal pattern metacharacters | 20 | ready |
| 58 | TS-COLLATE | COLLATE | Select comparison semantics for case and accents | 40 | ready |
| 59 | TS-PADDING | Trailing-space comparison | Distinguish padding behavior from stored length | 20 | ready |
| 60 | TS-DATESLICE | Half-open date filtering | Preserve all instants within consecutive periods | 40 | ready |
| 61 | TS-CONDITIONAL | Conditional filters | Combine optional search criteria under explicit NULL policy | 40 | ready |
| 62 | TS-PROCESSING | Logical query processing | Relate filter, projection, distinctness and ordering scopes | 40 | ready |

Exit sets · A-07330810965494, A-9a032db826ced4, A-e16e5513f16098

## 03 · Types and decisions


### Type systems

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 63 | TS-INTEGER | Integer types | Choose a width against signed range and growth | 20 | ready |
| 64 | TS-DECIMAL | DECIMAL and NUMERIC | Budget precision and scale for exact operations | 40 | ready |
| 65 | TS-FLOAT | FLOAT and REAL | Reason about approximation and tolerances | 40 | ready |
| 66 | TS-MONEY | MONEY and SMALLMONEY | Identify fixed currency scale limits | 20 | ready |
| 67 | TS-BIT | BIT | Distinguish true false and absent states | 16 | ready |
| 68 | TS-CHARS | CHAR and VARCHAR | Choose fixed or variable byte storage | 40 | ready |
| 69 | TS-NCHARS | NCHAR and NVARCHAR | Model Unicode length and supplementary characters | 40 | ready |
| 70 | TS-UTF8 | UTF-8 collations | Compare Unicode byte budgets | 24 | ready |
| 71 | TS-BINARY | BINARY and VARBINARY | Preserve bytes through representation changes | 40 | ready |
| 72 | TS-UUID | UNIQUEIDENTIFIER | Track globally distinct surrogate values | 20 | type |
| 73 | TS-VARIANT | SQL_VARIANT | Inspect mixed base types and comparison rules | 20 | type |
| 74 | TS-PRECEDENCE | Data type precedence | Predict implicit operand conversion | 40 | ready |

### Explicit conversion

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 75 | TS-CAST | CAST | Convert values into declared domains | 40 | ready |
| 76 | TS-CONVERT | CONVERT | Apply explicit conversion styles | 40 | ready |
| 77 | TS-TRY_CAST | TRY_CAST | Separate failed conversions from valid values | 40 | ready |
| 78 | TS-TRY_CONVERT | TRY_CONVERT | Quarantine invalid formatted data | 40 | ready |
| 79 | TS-PARSE | PARSE | Interpret culture-specific text | 24 | ready |
| 80 | TS-TRY_PARSE | TRY_PARSE | Handle culture-specific failures | 20 | ready |
| 81 | TS-ISNUMERIC | ISNUMERIC | Distinguish generic numeric recognition from target validity | 16 | ready |
| 82 | TS-ISDATE | ISDATE | Identify legacy date recognition limits | 16 | ready |

### Decision expressions

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 83 | TS-SIMPLECASE | Simple CASE | Map equality cases to typed labels | 40 | ready |
| 84 | TS-SEARCHED | Searched CASE | Order overlapping branch predicates | 40 | ready |
| 85 | TS-IIF | IIF | Choose one of two compatible return domains | 24 | ready |
| 86 | TS-CHOOSE | CHOOSE | Select from a one-based list | 16 | ready |
| 87 | TS-ISNULL | ISNULL | Replace missing data with type awareness | 40 | ready |
| 88 | TS-COALESCE | COALESCE | Prioritize multiple optional attributes | 40 | ready |
| 89 | TS-NULLIF | NULLIF | Turn a sentinel into a missing value | 40 | ready |
| 90 | TS-GREATEST | GREATEST | Compare scalar alternatives with mixed types | 40 | ready |
| 91 | TS-LEAST | LEAST | Bound values by the smallest available scalar | 40 | ready |

Exit sets · A-21d1ef8ddc2cc9, A-1f86f04e53320a, A-37c009c304b801

## 04 · Text processing


### Character semantics

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 92 | TS-LEN | LEN | Measure logical string length | 40 | ready |
| 93 | TS-DATALENGTH | DATALENGTH | Measure stored byte counts | 40 | ready |
| 94 | TS-ASCII | ASCII | Read a leading encoded byte | 16 | ready |
| 95 | TS-CHAR | CHAR | Construct a character under a code page | 16 | ready |
| 96 | TS-UNICODE | UNICODE | Inspect the first Unicode value | 20 | ready |
| 97 | TS-NCHAR | NCHAR | Construct a Unicode character | 16 | ready |
| 98 | TS-LOWER | LOWER | Normalize case under linguistic rules | 20 | ready |
| 99 | TS-UPPER | UPPER | Produce consistent uppercase labels | 20 | ready |

### Extraction

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 100 | TS-LEFT | LEFT | Take a variable-length prefix | 40 | ready |
| 101 | TS-RIGHT | RIGHT | Retain terminal identifier segments | 40 | ready |
| 102 | TS-SUBSTRING | SUBSTRING | Extract position-based spans | 40 | ready |
| 103 | TS-CHARINDEX | CHARINDEX | Locate a literal delimiter | 40 | ready |
| 104 | TS-PATINDEX | PATINDEX | Locate the first pattern match | 40 | ready |
| 105 | TS-REVERSE | REVERSE | Locate suffix structure by reversing text | 20 | ready |

### Normalization

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 106 | TS-LTRIM | LTRIM | Strip leading characters | 16 | ready |
| 107 | TS-RTRIM | RTRIM | Strip terminal padding | 16 | ready |
| 108 | TS-TRIM | TRIM | Normalize selected boundary characters | 40 | ready |
| 109 | TS-TRIMDIR | Positional TRIM | Select a specific end for cleanup | 16 | ready |
| 110 | TS-REPLACE | REPLACE | Substitute all matching occurrences | 40 | ready |
| 111 | TS-TRANSLATE | TRANSLATE | Apply one-to-one character mapping | 24 | ready |
| 112 | TS-STUFF | STUFF | Splice text at a specified position | 40 | ready |
| 113 | TS-REPLICATE | REPLICATE | Repeat strings for padding | 20 | ready |
| 114 | TS-SPACE | SPACE | Produce fixed-width separators | 12 | ready |

### Text assembly

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 115 | TS-PLUS | String addition | Trace implicit conversions and null propagation | 40 | ready |
| 116 | TS-PIPES | ANSI concatenation operator | Apply double-pipe null semantics | 20 | ready |
| 117 | TS-CONCAT | CONCAT | Assemble typed fragments | 40 | ready |
| 118 | TS-CONCAT_WS | CONCAT_WS | Join optional fields with a separator | 40 | ready |
| 119 | TS-STR | STR | Render fixed-width numeric text | 16 | ready |
| 120 | TS-FORMAT | FORMAT | Render values for a specific culture | 40 | ready |
| 121 | TS-FORMATMESSAGE | FORMATMESSAGE | Substitute typed values into a message | 20 | ready |
| 122 | TS-QUOTENAME | QUOTENAME | Delimit identifiers safely | 24 | ready |
| 123 | TS-STRING_ESCAPE | STRING_ESCAPE | Escape JSON text characters | 20 | ready |

### Similarity and regex

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 124 | TS-SOUNDEX | SOUNDEX | Compare phonetic signatures | 20 | ready |
| 125 | TS-DIFFERENCE | DIFFERENCE | Interpret Soundex similarity scores | 16 | ready |
| 126 | TS-EDIT_DISTANCE | EDIT_DISTANCE | Interpret insertion deletion and substitution costs | 20 | fuzzy |
| 127 | TS-EDIT_DISTANCE_SIMILARITY | EDIT_DISTANCE_SIMILARITY | Normalize edit scores across lengths | 16 | fuzzy |
| 128 | TS-JARO_WINKLER_DISTANCE | JARO_WINKLER_DISTANCE | Assess prefix-sensitive distance | 16 | fuzzy |
| 129 | TS-JARO_WINKLER_SIMILARITY | JARO_WINKLER_SIMILARITY | Calibrate name matching thresholds | 16 | fuzzy |
| 130 | TS-REGEXP_LIKE | REGEXP_LIKE | Validate structured formats using anchored patterns | 40 | ready |
| 131 | TS-REGEXP_COUNT | REGEXP_COUNT | Count regex occurrences | 24 | ready |
| 132 | TS-REGEXP_INSTR | REGEXP_INSTR | Interpret start and end match positions | 24 | ready |
| 133 | TS-REGEXP_SUBSTR | REGEXP_SUBSTR | Extract capture groups | 40 | ready |
| 134 | TS-REGEXP_REPLACE | REGEXP_REPLACE | Rewrite matched groups | 40 | ready |

### Legacy and modern text formats

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 135 | TS-SOUNDCOLL | Linguistic and binary comparison | Separate code-point order from linguistic weights | 24 | ready |
| 136 | TS-MAXTEXT | Large value types | Manage max-length expression propagation | 24 | ready |

Exit sets · A-df2a1b27da0ffb, A-634768413a6b72, A-da6fe728ad81c3

## 05 · Numeric computation


### Precision and rounding

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 137 | TS-ABS | ABS | Measure unsigned deviation | 40 | ready |
| 138 | TS-SIGN | SIGN | Classify direction including zero | 16 | ready |
| 139 | TS-ROUND | ROUND | Control scale, ties and truncation | 40 | ready |
| 140 | TS-CEILING | CEILING | Round toward positive infinity | 20 | ready |
| 141 | TS-FLOOR | FLOOR | Round toward negative infinity | 20 | ready |
| 142 | TS-POWER | POWER | Model exponential growth | 40 | ready |
| 143 | TS-SQRT | SQRT | Extract positive square roots | 20 | ready |
| 144 | TS-SQUARE | SQUARE | Measure squared deviations | 16 | ready |
| 145 | TS-EXP | EXP | Invert a natural log transform | 20 | ready |
| 146 | TS-LOG | LOG | Transform positive skewed measures | 24 | ready |
| 147 | TS-LOG10 | LOG10 | Interpret orders of magnitude | 16 | ready |
| 148 | TS-RAND | RAND | Assess seeded pseudorandom behavior | 24 | ready |

### Angles and cyclical measures

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 149 | TS-PI | PI | Define a circular period | 12 | ready |
| 150 | TS-RADIANS | RADIANS | Convert degrees to radians | 16 | ready |
| 151 | TS-DEGREES | DEGREES | Interpret an angle in degrees | 16 | ready |
| 152 | TS-SIN | SIN | Encode a cyclical position | 16 | ready |
| 153 | TS-COS | COS | Construct the complementary cyclical coordinate | 16 | ready |
| 154 | TS-TAN | TAN | Evaluate a slope by angle | 16 | ready |
| 155 | TS-COT | COT | Measure reciprocal slope | 12 | ready |
| 156 | TS-ASIN | ASIN | Recover a principal angle from a ratio | 16 | ready |
| 157 | TS-ACOS | ACOS | Calculate angular distance from normalized similarity | 16 | ready |
| 158 | TS-ATAN | ATAN | Recover an angle from a slope | 16 | ready |
| 159 | TS-ATN2 | ATN2 | Recover direction using two coordinates | 20 | ready |

### Bit manipulation

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 160 | TS-BITAND | Bitwise AND | Test individual flags | 40 | ready |
| 161 | TS-BITOR | Bitwise OR | Combine independent flags | 20 | ready |
| 162 | TS-BITXOR | Bitwise XOR | Toggle selected bits | 20 | ready |
| 163 | TS-BITNOT | Bitwise NOT | Invert a fixed-width pattern | 16 | ready |
| 164 | TS-BIT_COUNT | BIT_COUNT | Count enabled flags | 20 | ready |
| 165 | TS-GET_BIT | GET_BIT | Inspect a single offset | 16 | ready |
| 166 | TS-SET_BIT | SET_BIT | Set or clear a flag | 16 | ready |
| 167 | TS-LEFT_SHIFT | LEFT_SHIFT | Scale a bit pattern left | 16 | ready |
| 168 | TS-RIGHT_SHIFT | RIGHT_SHIFT | Shift a pattern toward lower positions | 16 | ready |

Exit sets · A-3c4c625b522f33, A-a4a84bcae0848e, A-b324a6454014fd

## 06 · Time and calendars


### Temporal domains

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 169 | TS-DATE | Date-only values | Separate calendar dates from instants | 40 | ready |
| 170 | TS-TIME | Time of day | Compare clock values at chosen precision | 40 | ready |
| 171 | TS-LEGACY | DATETIME and SMALLDATETIME | Identify legacy rounding and range loss | 20 | ready |
| 172 | TS-DT2 | DATETIME2 | Choose fractional precision without offset | 40 | ready |
| 173 | TS-DTO | DATETIMEOFFSET | Preserve offsets while comparing instants | 40 | ready |

### Clocks

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 174 | TS-GETDATE | GETDATE | Identify server local time precision | 16 | ready |
| 175 | TS-CURRENT_TIMESTAMP | CURRENT_TIMESTAMP | Recognize the standard legacy timestamp expression | 12 | ready |
| 176 | TS-CURRENT_DATE | CURRENT_DATE | Isolate current server date | 12 | ready |
| 177 | TS-GETUTCDATE | GETUTCDATE | Interpret legacy UTC readings | 16 | ready |
| 178 | TS-SYSDATETIME | SYSDATETIME | Capture finer local timestamps | 16 | ready |
| 179 | TS-SYSUTCDATETIME | SYSUTCDATETIME | Select precise UTC boundaries | 20 | ready |
| 180 | TS-SYSDATETIMEOFFSET | SYSDATETIMEOFFSET | Retain server offset with the instant | 16 | ready |
| 181 | TS-CURRENT_TIMEZONE | CURRENT_TIMEZONE | Identify the server time zone label | 12 | ready |
| 182 | TS-CURRENT_TIMEZONE_ID | CURRENT_TIMEZONE_ID | Distinguish a zone ID from a display label | 12 | ready |

### Construction

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 183 | TS-DATEFROMPARTS | DATEFROMPARTS | Validate year month and day components | 24 | ready |
| 184 | TS-TIMEFROMPARTS | TIMEFROMPARTS | Build clock values with scaled fractions | 20 | ready |
| 185 | TS-DATETIMEFROMPARTS | DATETIMEFROMPARTS | Assemble legacy timestamps | 16 | ready |
| 186 | TS-SMALLDATETIMEFROMPARTS | SMALLDATETIMEFROMPARTS | Build minute-resolution values | 12 | ready |
| 187 | TS-DATETIME2FROMPARTS | DATETIME2FROMPARTS | Compose precise timestamps | 20 | ready |
| 188 | TS-DATETIMEOFFSETFROMPARTS | DATETIMEOFFSETFROMPARTS | Construct an offset-aware timestamp | 20 | ready |

### Calendar math

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 189 | TS-DAY | DAY | Extract calendar day numbers | 16 | ready |
| 190 | TS-MONTH | MONTH | Extract month numbers | 16 | ready |
| 191 | TS-YEAR | YEAR | Resolve the calendar year | 16 | ready |
| 192 | TS-DATEPART | DATEPART | Extract units including week and offset | 40 | ready |
| 193 | TS-DATENAME | DATENAME | Interpret localized calendar names | 40 | ready |
| 194 | TS-DATEADD | DATEADD | Shift calendar boundaries | 40 | ready |
| 195 | TS-BIGDATE | Bigint DATEADD | Assess large interval ranges | 16 | ready |
| 196 | TS-DATEDIFF | DATEDIFF | Count crossed boundaries | 40 | ready |
| 197 | TS-DATEDIFF_BIG | DATEDIFF_BIG | Handle long spans at fine precision | 24 | ready |
| 198 | TS-EOMONTH | EOMONTH | Locate month end under offsets | 40 | ready |
| 199 | TS-DATETRUNC | DATETRUNC | Align instants to period starts | 40 | ready |
| 200 | TS-DATE_BUCKET | DATE_BUCKET | Anchor fixed-width calendar buckets | 40 | ready |
| 201 | TS-ISOWEEK | ISO weeks and week years | Assign cross-year periods consistently | 40 | ready |

### Zone calculations

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 202 | TS-SWITCHOFFSET | SWITCHOFFSET | Re-express the same instant | 24 | ready |
| 203 | TS-TODATETIMEOFFSET | TODATETIMEOFFSET | Attach an offset to a local clock reading | 24 | ready |
| 204 | TS-ZONE | AT TIME ZONE | Apply named zone rules to temporal inputs | 40 | ready |
| 205 | TS-DST | Daylight saving gaps and overlaps | Distinguish skipped and repeated local times | 40 | ready |

Exit sets · A-941866ae965f03, A-e454f457890294, A-9f015ae8f2e44f

## 07 · Grouped analysis


### Grouped shape

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 206 | TS-AGGREGATE | Aggregate grain | Distinguish row and group expressions | 40 | ready |
| 207 | TS-GROUP | GROUP BY | Form distinct grouping keys | 40 | ready |
| 208 | TS-MULTI | Composite grouping | Separate nested business dimensions | 40 | ready |
| 209 | TS-HAVING | HAVING | Apply post-aggregation predicates | 40 | ready |
| 210 | TS-COUNT | COUNT | Distinguish rows and known values | 40 | ready |
| 211 | TS-COUNT_BIG | COUNT_BIG | Budget counters beyond integer range | 20 | volume |
| 212 | TS-COUNTDISTINCT | Distinct aggregation | Measure unique nonmissing inputs | 40 | ready |
| 213 | TS-SUM | SUM | Accumulate measures at a defined grain | 40 | ready |
| 214 | TS-AVG | AVG | Define denominators and return precision | 40 | ready |
| 215 | TS-MIN | MIN | Identify the smallest comparable value | 40 | ready |
| 216 | TS-MAX | MAX | Identify a group maximum | 40 | ready |
| 217 | TS-CONDITIONALAGG | Conditional aggregation | Segment measures without changing base grain | 40 | ready |
| 218 | TS-NULLGROUP | All-NULL groups | Separate empty input from all-missing input | 40 | ready |

### Statistical summaries

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 219 | TS-STDEV | STDEV | Estimate sample dispersion | 40 | ready |
| 220 | TS-STDEVP | STDEVP | Describe population dispersion | 24 | ready |
| 221 | TS-VAR | VAR | Interpret sample variance | 24 | ready |
| 222 | TS-VARP | VARP | Quantify full-population variance | 20 | ready |
| 223 | TS-APPROX_COUNT_DISTINCT | APPROX_COUNT_DISTINCT | Choose acceptable cardinality error | 40 | ready |
| 224 | TS-APPROX_PERCENTILE_CONT | APPROX_PERCENTILE_CONT | Interpret approximate interpolated quantiles | 40 | ready |
| 225 | TS-APPROX_PERCENTILE_DISC | APPROX_PERCENTILE_DISC | Estimate quantiles on the observed domain | 24 | ready |
| 226 | TS-PRODUCT | PRODUCT | Model multiplicative accumulation | 24 | ready |

### Additional aggregate capabilities

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 227 | TS-ANY_VALUE | ANY_VALUE | Recognize arbitrary representative selection within a group | 20 | newbuild |
| 228 | TS-MEDIANFN | MEDIAN aggregate | Distinguish a direct median aggregate from analytic interpolation | 20 | newbuild |
| 229 | TS-QUANTILE | QUANTILE | State a quantile argument and order contract | 20 | newbuild |
| 230 | TS-APPROX_MEDIAN | APPROX_MEDIAN | Assess median approximation error | 16 | newbuild |
| 231 | TS-APPROX_QUANTILE | APPROX_QUANTILE | Evaluate approximate group thresholds | 16 | newbuild |

### Multi-level summaries

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 232 | TS-SETS | GROUPING SETS | Combine independent subtotal levels | 40 | ready |
| 233 | TS-ROLLUP | ROLLUP | Plan hierarchical subtotal paths | 40 | ready |
| 234 | TS-CUBE | CUBE | Account for all dimension combinations | 40 | ready |
| 235 | TS-GROUPING | GROUPING | Separate subtotal nulls from data nulls | 40 | ready |
| 236 | TS-GROUPING_ID | GROUPING_ID | Decode a subtotal bit mask | 40 | ready |
| 237 | TS-STRING_AGG | STRING_AGG | Combine ordered group values | 40 | ready |
| 238 | TS-CHECKSUM_AGG | CHECKSUM_AGG | Screen groups for changes | 20 | ready |

Exit sets · A-d1c0e90c9966be, A-76ba42083d6e9a, A-ec905a961c2807

## 08 · Relationships and sets


### Relational composition

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 239 | TS-JOIN | Join predicates and grain | Predict fanout using key uniqueness | 40 | ready |
| 240 | TS-INNER | INNER JOIN | Retain matching combinations | 40 | ready |
| 241 | TS-LEFTJOIN | LEFT OUTER JOIN | Preserve the left population | 40 | ready |
| 242 | TS-RIGHTJOIN | RIGHT OUTER JOIN | Track the preserved right population | 24 | ready |
| 243 | TS-FULL | FULL OUTER JOIN | Reconcile two populations symmetrically | 40 | ready |
| 244 | TS-CROSS | CROSS JOIN | Budget all combinations | 40 | ready |
| 245 | TS-SELF | Self joins | Resolve two roles of one table | 40 | ready |
| 246 | TS-NONKEY | Range joins | Associate events with validity bands | 40 | ready |
| 247 | TS-COMPOSITE | Composite key joins | Match every key component | 40 | ready |
| 248 | TS-BRIDGE | Many-to-many joins | Traverse a bridge without misweighting | 40 | ready |
| 249 | TS-CHAIN | Multi-table joins | Compose joins at compatible grains | 40 | ready |
| 250 | TS-ONWHERE | ON versus WHERE | Separate matching criteria from survival conditions | 40 | ready |
| 251 | TS-PREAGG | Pre-aggregation before joining | Align measures before combination | 40 | ready |

### Subqueries

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 252 | TS-SCALAR | Scalar subqueries | Enforce a single-value result | 40 | ready |
| 253 | TS-DERIVED | Derived tables | Expose named intermediate columns | 40 | ready |
| 254 | TS-LIST | Membership subqueries | Compare one domain to a relation | 40 | ready |
| 255 | TS-CORR | Correlated subqueries | Track references to an outer row | 40 | ready |
| 256 | TS-EXISTS | EXISTS | Test for a qualifying related row | 40 | ready |
| 257 | TS-ANTI | NOT EXISTS | Identify missing relationships | 40 | ready |
| 258 | TS-ANY | ANY and SOME | Model existential comparisons | 40 | ready |
| 259 | TS-ALL | ALL quantified comparisons | Reason about universal and empty sets | 40 | ready |
| 260 | TS-DIVISION | Relational division | Require coverage of a whole reference set | 40 | ready |
| 261 | TS-CROSSAPPLY | CROSS APPLY | Expand dependent row sources | 40 | ready |
| 262 | TS-OUTERAPPLY | OUTER APPLY | Retain empty dependent results | 40 | ready |

### Row generators

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 263 | TS-VALUES | Table value constructor | Define compatible in-memory rows | 40 | ready |
| 264 | TS-STRING_SPLIT | STRING_SPLIT | Expand tokens including empty segments | 40 | tokens |
| 265 | TS-ORDINAL | Split ordinal positions | Recover token order explicitly | 20 | tokens |
| 266 | TS-GENERATE_SERIES | GENERATE_SERIES | Construct bounded numeric sequences | 40 | ready |
| 267 | TS-REGEXP_MATCHES | REGEXP_MATCHES | Expand capture records | 40 | ready |
| 268 | TS-REGEXP_SPLIT_TO_TABLE | REGEXP_SPLIT_TO_TABLE | Split structured text on complex separators | 40 | tokens |

### Set operators

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 269 | TS-UNIONALL | UNION ALL | Stack compatible result shapes | 40 | ready |
| 270 | TS-UNION | UNION | Deduplicate across projected rows | 40 | ready |
| 271 | TS-INTERSECT | INTERSECT | Find distinct shared tuples | 40 | ready |
| 272 | TS-EXCEPT | EXCEPT | Compute a directional difference | 40 | ready |
| 273 | TS-SETORDER | Set operator precedence | Control mixed set expressions | 24 | ready |

Exit sets · A-49d3a9050eccd1, A-0ef3acb62553d0, A-28cc7e8cbc2f36

## 09 · Windows and advanced shapes


### Common table expressions

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 274 | TS-CTE | Nonrecursive CTE | Name a statement-scoped relation | 40 | ready |
| 275 | TS-CTECHAIN | Chained CTEs | Compose staged transformations | 40 | ready |
| 276 | TS-RECURSIVE | Recursive CTE | Define anchor, recursive step and termination | 40 | ready |
| 277 | TS-DEPTH | MAXRECURSION | Distinguish a depth guard from cycle handling | 20 | ready |
| 278 | TS-PATH | Hierarchical path construction | Track roots depth and lineage | 40 | ready |
| 279 | TS-CYCLE | Cycle detection | Detect repeated ancestors per path | 40 | cycle |

### Window definition

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 280 | TS-OVER | OVER | Preserve detail while annotating rows | 40 | ready |
| 281 | TS-PARTITION | PARTITION BY | Define independent analytic populations | 40 | ready |
| 282 | TS-WORDER | Window ordering | Order calculations independently of display | 40 | ready |
| 283 | TS-ROWS | ROWS frames | Bound by physical row offsets | 40 | ready |
| 284 | TS-RANGE | RANGE frames | Include ordering peers consistently | 40 | ready |
| 285 | TS-BOUNDS | Window frame endpoints | Distinguish bounded and unbounded endpoints | 40 | ready |
| 286 | TS-NAMED | Named WINDOW clause | Reuse compatible specifications | 24 | ready |

### Ranking and navigation

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 287 | TS-ROW_NUMBER | ROW_NUMBER | Provide unique positions with stable tie breaks | 40 | ready |
| 288 | TS-RANK | RANK | Retain peer ties and gaps | 40 | ready |
| 289 | TS-DENSE_RANK | DENSE_RANK | Count distinct preceding peer groups | 40 | ready |
| 290 | TS-NTILE | NTILE | Distribute rows into near-equal buckets | 40 | ready |
| 291 | TS-PERCENT_RANK | PERCENT_RANK | Interpret relative rank in a partition | 40 | ready |
| 292 | TS-CUME_DIST | CUME_DIST | Measure cumulative peer proportion | 40 | ready |
| 293 | TS-PERCENTILE_CONT | PERCENTILE_CONT | Interpolate within an ordered distribution | 40 | ready |
| 294 | TS-PERCENTILE_DISC | PERCENTILE_DISC | Select an observed percentile threshold | 40 | ready |
| 295 | TS-LAG | LAG | Access a preceding observation at an offset | 40 | ready |
| 296 | TS-LEAD | LEAD | Inspect future observations within a partition | 40 | ready |
| 297 | TS-FIRST_VALUE | FIRST_VALUE | Select the first value in a frame | 40 | ready |
| 298 | TS-LAST_VALUE | LAST_VALUE | Locate a terminal value within the chosen frame | 40 | ready |
| 299 | TS-IGNORE | IGNORE NULLS and RESPECT NULLS | Distinguish gaps from explicit missing observations | 40 | ready |

### Longitudinal calculations

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 300 | TS-RUNNING | Running balances | Accumulate signed measures in sequence | 40 | ready |
| 301 | TS-ROLLING | Rolling windows | Separate row-count windows from calendar windows | 40 | ready |
| 302 | TS-DELTA | Period-over-period changes | Compute aligned changes over time | 40 | ready |
| 303 | TS-ISLANDS | Gaps and islands | Identify maximal consecutive runs | 40 | ready |
| 304 | TS-SESSIONIZE | Sessionization | Segment activity using inactivity thresholds | 40 | ready |
| 305 | TS-TOPGROUP | Top N per partition | Apply a declared tie policy per entity | 40 | ready |
| 306 | TS-DEDUP | Deterministic deduplication | Define survivors by a stable business key | 40 | ready |
| 307 | TS-ASOF | As-of lookups | Match the latest eligible history row | 40 | ready |
| 308 | TS-CALENDAR | Calendar densification | Fill absent periods at fixed grain | 40 | ready |

### Shape transformations

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 309 | TS-PIVOT | PIVOT | Rotate measures onto a known column domain | 40 | ready |
| 310 | TS-UNPIVOT | UNPIVOT | Normalize wide measures | 40 | shape |
| 311 | TS-TRANSPOSE | Multi-measure reshaping | Preserve paired metrics during reshaping | 40 | shape |

Exit sets · A-3929e4c90b2f9f, A-b9f4200518bf58, A-1b4aa35132f104

## 10 · Data modeling and DDL


### Logical modeling

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 312 | TS-CANDIDATE | Candidate keys | Find minimal identifying attributes | 40 | ready |
| 313 | TS-NATURAL | Natural and surrogate keys | Separate durable identity from changing codes | 40 | ready |
| 314 | TS-FD | Functional dependencies | Infer determinants from business rules | 40 | ready |
| 315 | TS-NF1 | First normal form | Represent repeating attributes as rows | 40 | ready |
| 316 | TS-NF2 | Second normal form | Remove dependencies on part of a compound key | 40 | ready |
| 317 | TS-NF3 | Third normal form | Isolate transitive dependencies | 40 | ready |
| 318 | TS-BCNF | Boyce-Codd normal form | Evaluate every nontrivial determinant | 40 | model |
| 319 | TS-DENORM | Intentional denormalization | Budget read benefits against update anomalies | 40 | ready |

### Structural operations

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 320 | TS-CREATEDB | Database creation and file layout | Plan data and log capacity in a disposable instance | 40 | instance |
| 321 | TS-CREATESCHEMA | Schema creation and ownership | Separate names from permission boundaries | 40 | ddl |
| 322 | TS-CREATETABLE | CREATE TABLE | Specify grain, columns and nullability | 40 | ddl |
| 323 | TS-ALTERTABLE | ALTER TABLE | Stage compatible column changes | 40 | ddl |
| 324 | TS-DROPTABLE | DROP TABLE | Determine dependency-safe removal order | 40 | ddl |
| 325 | TS-RENAME | Object renaming | Trace stale references after renames | 20 | ddl |
| 326 | TS-DEFAULTS | DEFAULT constraints | Supply omitted values consistently | 40 | ddl |
| 327 | TS-REQUIRED | NOT NULL constraints | Enforce required values | 40 | ddl |
| 328 | TS-CHECK | CHECK constraints | Enforce row predicates with unknown semantics | 40 | ddl |
| 329 | TS-PK | PRIMARY KEY | Enforce unique non-null identity | 40 | ddl |
| 330 | TS-UNIQUE | UNIQUE constraints | Constrain alternate keys with SQL Server NULL behavior | 40 | ddl |
| 331 | TS-FK | FOREIGN KEY | Enforce valid references | 40 | ddl |
| 332 | TS-CASCADE | Referential actions | Plan dependent updates and deletes | 40 | ddl |
| 333 | TS-TRUST | Constraint trust and revalidation | Distinguish enabled and trusted checks | 40 | ddl |
| 334 | TS-COMPUTED | Computed columns | Define a derived attribute | 40 | ddl |
| 335 | TS-PERSIST | Persisted computed columns | Evaluate storage and determinism requirements | 40 | ddl |
| 336 | TS-SPARSE | Sparse columns | Evaluate storage for mostly missing attributes | 20 | ddl |
| 337 | TS-COLLATIONDB | Collation design | Resolve schema and temporary comparison conflicts | 40 | ddl |

### Generated values

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 338 | TS-IDENTITY | IDENTITY | Define generated increments and reseed behavior | 40 | ddl |
| 339 | TS-SCOPEID | SCOPE_IDENTITY | Identify the last same-scope identity | 20 | ddl |
| 340 | TS-GLOBALID | @@IDENTITY | Separate session and scope identity | 16 | ddl |
| 341 | TS-IDENT_CURRENT | IDENT_CURRENT | Distinguish object-wide last values | 16 | ddl |
| 342 | TS-IDENT_SEED | IDENT_SEED | Inspect identity origin | 12 | ddl |
| 343 | TS-IDENT_INCR | IDENT_INCR | Inspect identity increments | 12 | ddl |
| 344 | TS-IDENTITYINSERT | IDENTITY_INSERT | Preserve imported identities in a controlled load | 40 | ddl |
| 345 | TS-SEQUENCE | Sequence objects | Plan reusable allocation across tables | 40 | ddl |
| 346 | TS-NEXTVAL | NEXT VALUE FOR | Control allocation order and consumption | 40 | ddl |
| 347 | TS-NEWID | NEWID | Generate unique surrogate identifiers | 20 | ddl |
| 348 | TS-NEWSEQUENTIALID | NEWSEQUENTIALID | Compare local sequential allocation with random keys | 20 | ddl |
| 349 | TS-ROWVERSION | ROWVERSION | Recognize a database change token | 40 | ddl |

Exit sets · A-3ac5d557f6a693, A-1e1612bd23ae00, A-d3818339a81194

## 11 · Mutations and working sets


### Data modification

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 350 | TS-INSERT | INSERT VALUES | Create records with explicit column alignment | 40 | write |
| 351 | TS-INSERTSELECT | INSERT SELECT | Load a set with type and key validation | 40 | ddl |
| 352 | TS-UPDATE | UPDATE | Scope changed attributes and rows | 40 | write |
| 353 | TS-UPDATEJOIN | UPDATE FROM | Choose exactly one source per target | 40 | ddl |
| 354 | TS-DELETE | DELETE | Limit removals while respecting dependencies | 40 | write |
| 355 | TS-TRUNCATE | TRUNCATE TABLE | Evaluate page deallocation and identity effects | 40 | ddl |
| 356 | TS-OUTPUT | OUTPUT | Capture affected keys and before or after images | 40 | write |
| 357 | TS-MERGE | MERGE | Reason about match classification and multi-match failures | 40 | ddl |
| 358 | TS-SELECTINTO | SELECT INTO | Infer and check a new table shape | 40 | ddl |
| 359 | TS-BULK | Bulk import | Specify encodings, delimiters and rejection policy | 40 | file |
| 360 | TS-BCP | Bulk export and bcp | Protect delimiters and null semantics across round trips | 40 | file |

### Temporary storage

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 361 | TS-TEMP | Local temporary tables | Stage intermediate rows with session scope | 40 | ddl |
| 362 | TS-GLOBALTEMP | Global temporary tables | Reason about shared temporary lifetimes | 20 | multi |
| 363 | TS-DECLARE | DECLARE and scalar variables | Define local state and assign types | 40 | ddl |
| 364 | TS-ASSIGN | SET versus SELECT assignment | Handle no-row and multirow assignments | 24 | ddl |
| 365 | TS-TABLEVAR | Table variables | Model batch-scoped intermediate relations | 40 | ddl |
| 366 | TS-TABLETYPE | User-defined table types | Define a reusable structured parameter contract | 40 | ddl |
| 367 | TS-BATCH | GO and batch boundaries | Separate client batches from server statements | 20 | ddl |

### Transaction control

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 368 | TS-TRANSACTION | Explicit transactions | Define an atomic unit and its session lifetime | 40 | write |
| 369 | TS-COMMIT | COMMIT | Distinguish logical completion and durability | 40 | write |
| 370 | TS-ROLLBACK | ROLLBACK | Restore prior state on failure | 40 | write |
| 371 | TS-SAVEPOINT | SAVE TRANSACTION | Recover partially within a valid transaction | 40 | write |
| 372 | TS-NESTED | Nested transaction behavior | Track outer ownership of a transaction | 40 | write |
| 373 | TS-TRANCOUNT | @@TRANCOUNT | Track opening and closing levels | 20 | write |
| 374 | TS-XACT_STATE | XACT_STATE | Distinguish committable, absent and doomed states | 24 | write |
| 375 | TS-IMPLICIT | Implicit transaction mode | Identify statements opening implicit transactions | 24 | write |
| 376 | TS-ABORT | XACT_ABORT | Analyze runtime error handling by session policy | 40 | write |
| 377 | TS-BATCHDML | Batched modifications | Use stable checkpoints and bounded commits | 40 | ddl |

Exit sets · A-67cbfc58499146, A-9f6386aa0b2f60, A-226fca9a9bbcbc

## 12 · Programmability


### Control flow

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 378 | TS-IF | IF and ELSE | Branch on nullable predicates | 40 | ddl |
| 379 | TS-BLOCK | BEGIN and END | Scope multiple statements under a branch | 16 | ddl |
| 380 | TS-WHILE | WHILE | Bound iterative processing and guarantee termination | 40 | ddl |
| 381 | TS-BREAK | BREAK | Exit the nearest active loop | 12 | ddl |
| 382 | TS-CONTINUE | CONTINUE | Skip a loop remainder safely | 12 | ddl |
| 383 | TS-RETURN | RETURN | End a module with an integer status | 20 | ddl |
| 384 | TS-PRINT | PRINT | Report bounded diagnostics | 16 | ddl |
| 385 | TS-WAIT | WAITFOR | Bound delayed execution in a lab | 16 | multi |
| 386 | TS-CURSOR | Cursor lifecycle | Manage row traversal and cleanup | 40 | ddl |
| 387 | TS-FETCHSTATUS | @@FETCH_STATUS | Associate fetch status with the latest cursor operation | 16 | ddl |

### Exceptions

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 388 | TS-TRY | TRY and CATCH | Separate catchable runtime errors from compilation failures | 40 | ddl |
| 389 | TS-THROW | THROW | Preserve original error context or report a new failure | 40 | ddl |
| 390 | TS-RAISERROR | RAISERROR | Interpret legacy severity and formatting behavior | 24 | ddl |
| 391 | TS-ERROR_NUMBER | ERROR_NUMBER | Classify errors by code | 12 | ddl |
| 392 | TS-ERROR_MESSAGE | ERROR_MESSAGE | Capture error details without disclosing secrets | 12 | ddl |
| 393 | TS-ERROR_LINE | ERROR_LINE | Locate a failing statement in the right batch | 12 | ddl |
| 394 | TS-ERROR_STATE | ERROR_STATE | Distinguish contexts sharing an error number | 12 | ddl |
| 395 | TS-ERROR_SEVERITY | ERROR_SEVERITY | Interpret failure severity | 12 | ddl |
| 396 | TS-ERROR_PROCEDURE | ERROR_PROCEDURE | Trace module-level failures | 12 | ddl |
| 397 | TS-ERRORLEGACY | @@ERROR | Read immediate status before another statement | 12 | ddl |
| 398 | TS-SAFETX | Transaction-safe error handling | Respect caller transactions on exceptions | 40 | ddl |

### Reusable objects

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 399 | TS-VIEW | Views | Encapsulate a relational result contract | 40 | ddl |
| 400 | TS-VIEWWRITE | Updatable views and CHECK OPTION | Preserve the view predicate after modifications | 40 | ddl |
| 401 | TS-BINDING | SCHEMABINDING | Protect object dependencies from breaking changes | 40 | ddl |
| 402 | TS-PROC | Stored procedures | Separate parameter contracts and returned result sets | 40 | ddl |
| 403 | TS-PARAMS | Input and default parameters | Distinguish omitted from explicitly null inputs | 40 | ddl |
| 404 | TS-OUTPARAM | Output parameters | Return scalar state to a caller | 40 | ddl |
| 405 | TS-TVP | Table-valued parameters | Pass a strongly typed read-only set | 40 | ddl |
| 406 | TS-NOCOUNT | SET NOCOUNT | Manage protocol row-count messages | 16 | ddl |
| 407 | TS-ROWCOUNT | @@ROWCOUNT | Capture affected rows immediately | 20 | ddl |
| 408 | TS-ROWCOUNT_BIG | ROWCOUNT_BIG | Read wide affected-row counts | 12 | ddl |
| 409 | TS-SCALARFN | Scalar user-defined functions | Express deterministic scalar transformations | 40 | ddl |
| 410 | TS-INLINEFN | Inline table-valued functions | Parameterize a single relational expression | 40 | ddl |
| 411 | TS-MULTIFN | Multi-statement table-valued functions | Stage return rows within a function | 40 | ddl |
| 412 | TS-DMLTRIGGER | DML triggers | Enforce statement-wide rules | 40 | ddl |
| 413 | TS-TRANSITION | inserted and deleted tables | Correlate before and after sets | 40 | ddl |
| 414 | TS-INSTEAD | INSTEAD OF triggers | Route modifications through a view | 40 | ddl |
| 415 | TS-DDLTRIGGER | DDL triggers | Scope change notifications without blocking recovery | 40 | instance |
| 416 | TS-DYNAMIC | Dynamic SQL | Separate query shape from input values | 40 | ddl |
| 417 | TS-EXEC | EXECUTE and batch scope | Resolve names and scope in invoked statements | 40 | ddl |
| 418 | TS-PARAMDYN | sp_executesql | Define strongly typed bound parameters | 40 | ddl |
| 419 | TS-DYNPIVOT | Dynamic pivot contracts | Validate and delimit changing column domains | 40 | ddl |

### Additional module boundaries

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 420 | TS-SYNONYM | Synonyms | Check late-bound object references | 20 | ddl |
| 421 | TS-MODULEUPDATE | CREATE OR ALTER | Preserve object identity and permissions during deployment | 24 | ddl |
| 422 | TS-MODULESET | Persisted module SET options | Distinguish creation-time and execution-time options | 20 | ddl |
| 423 | TS-RECOMPILEPROC | Procedure-level recompilation | Compare persistent and per-call recompile choices | 20 | ddl |
| 424 | TS-OUTPUTINTO | OUTPUT INTO | Persist generated row mappings from a statement | 24 | ddl |

Exit sets · A-bbf9c53f119a82, A-a3738121d1c997, A-705ca4cb591af5

## 13 · Concurrency


### Isolation semantics

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 425 | TS-ACID | ACID properties | Distinguish atomicity, isolation and durability | 40 | multi |
| 426 | TS-DIRTY | Dirty reads | Detect dependence on uncommitted values | 40 | multi |
| 427 | TS-NONREPEAT | Nonrepeatable reads | Track changed values between reads | 40 | multi |
| 428 | TS-PHANTOM | Phantom reads | Track changes to predicate membership | 40 | multi |
| 429 | TS-LOST | Lost updates | Recognize stale read-modify-write cycles | 40 | multi |
| 430 | TS-UNCOMMITTED | READ UNCOMMITTED | Assess inconsistent scans under relaxed isolation | 40 | multi |
| 431 | TS-COMMITTED | READ COMMITTED | Separate committed reads from transaction snapshots | 40 | multi |
| 432 | TS-REPEATABLE | REPEATABLE READ | Protect previously read records | 40 | multi |
| 433 | TS-SERIAL | SERIALIZABLE | Prevent phantom membership changes | 40 | multi |
| 434 | TS-VERSIONING | Row versioning | Measure version lifetime against reader duration | 40 | multi |
| 435 | TS-RCSI | Read committed snapshot | Reason about statement-level snapshots | 40 | isodb |
| 436 | TS-SNAPSHOT | SNAPSHOT isolation | Detect write conflicts and repeatable versions | 40 | isodb |
| 437 | TS-SKEW | Write skew | Recognize invariant violations across disjoint updates | 40 | isodb |
| 438 | TS-OPTIMISTIC | Optimistic concurrency | Detect stale tokens and handle conflicts | 40 | multi |

### Lock diagnostics

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 439 | TS-LOCK | Shared and exclusive locks | Interpret compatible readers and incompatible writers | 40 | multi |
| 440 | TS-UPLOCK | Update locks | Distinguish reservation from exclusive modification | 40 | multi |
| 441 | TS-INTENT | Intent locks | Relate parent resource modes to child locks | 24 | multi |
| 442 | TS-RANGELOCK | Key-range locks | Relate gap protection to access paths | 40 | multi |
| 443 | TS-ESCALATE | Lock escalation | Evaluate granularity changes under pressure | 40 | multi |
| 444 | TS-BLOCKER | Blocking chains | Identify head blockers and wait dependencies | 40 | multi |
| 445 | TS-TIMEOUT | Lock timeouts | Bound waiting and clean up transaction state | 40 | multi |
| 446 | TS-DEADLOCK | Deadlocks | Distinguish cyclic waits from ordinary blocking | 40 | multi |
| 447 | TS-DEADGRAPH | Deadlock graphs | Trace resource ownership and victim selection | 40 | trace |
| 448 | TS-RETRY | Retry and backoff | Define safe idempotent retries after transient failure | 40 | multi |
| 449 | TS-APPLOCK | Application locks | Coordinate a named business critical section | 40 | multi |
| 450 | TS-READPAST | READPAST queue semantics | Assess skipped locked work and starvation | 40 | multi |
| 451 | TS-HOLDLOCK | HOLDLOCK and UPDLOCK protocols | Protect conditional writes within explicit transactions | 40 | multi |
| 452 | TS-NOLOCK | NOLOCK limitations | Recognize duplicate missing and inconsistent reads | 20 | multi |
| 453 | TS-OPTLOCK | Optimized locking | Evaluate transaction ID locking and qualification behavior | 20 | edition |

Exit sets · A-db497bd3c157a4, A-e30e61fd94899b, A-3844a50d249a43

## 14 · Documents and specialized types


### JSON processing

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 454 | TS-ISJSON | ISJSON | Distinguish syntactic validity from a required shape | 40 | ready |
| 455 | TS-JSONPATH | JSON paths | Distinguish lax and strict navigation | 40 | ready |
| 456 | TS-JSON_VALUE | JSON_VALUE | Extract scalar members and preserve types | 40 | ready |
| 457 | TS-JSON_QUERY | JSON_QUERY | Retain structured fragments | 40 | json |
| 458 | TS-JSON_MODIFY | JSON_MODIFY | Model insert update and deletion in document text | 40 | ready |
| 459 | TS-OPENJSON | OPENJSON | Expand objects and arrays into typed rows | 40 | ready |
| 460 | TS-FORJSON | FOR JSON PATH | Control nested output and null omission | 40 | ready |
| 461 | TS-AUTOJSON | FOR JSON AUTO | Predict shape from source hierarchy | 20 | ready |
| 462 | TS-JSON_PATH_EXISTS | JSON_PATH_EXISTS | Distinguish absent paths from present nulls | 40 | ready |
| 463 | TS-JSON_OBJECT | JSON_OBJECT | Construct named object properties | 40 | ready |
| 464 | TS-JSON_ARRAY | JSON_ARRAY | Preserve element order and missing policy | 40 | ready |
| 465 | TS-JSON_OBJECTAGG | JSON_OBJECTAGG | Collect keyed measures at group grain | 40 | ready |
| 466 | TS-JSON_ARRAYAGG | JSON_ARRAYAGG | Collect ordered members per group | 40 | ready |
| 467 | TS-NATIVEJSON | Native JSON type | Compare native document storage to text | 40 | json |
| 468 | TS-JSON_CONTAINS | JSON_CONTAINS | Test typed membership in native JSON | 40 | json |
| 469 | TS-JSONWILD | Array wildcards and WITH ARRAY WRAPPER | Return multiple path matches as arrays | 40 | json |
| 470 | TS-JSONINDEX | JSON indexes | Assess path indexing requirements | 40 | jsonlab |

### XML processing

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 471 | TS-XML | XML data type | Differentiate fragments from single-root documents | 40 | ready |
| 472 | TS-XQUERY | XQuery paths | Select elements attributes and text nodes | 40 | ready |
| 473 | TS-XMLVALUE | XML value method | Extract a typed singleton | 40 | ready |
| 474 | TS-XMLEXIST | XML exist method | Test for a nonempty sequence | 40 | ready |
| 475 | TS-XMLNODES | XML nodes method | Expand repeated elements to context rows | 40 | xml |
| 476 | TS-XMLQUERY | XML query method | Return a structured fragment | 40 | ready |
| 477 | TS-XMLMODIFY | XML modify method | Apply XML DML to a target node | 40 | xmlLab |
| 478 | TS-XMLNS | XML namespaces | Bind names to the correct URI | 40 | xml |
| 479 | TS-TYPEDXML | XML schema collections | Validate typed XML at ingestion | 40 | xmlLab |
| 480 | TS-FORXML | FOR XML PATH | Control hierarchy and escaping | 40 | ready |
| 481 | TS-XMLRAW | FOR XML RAW | Define row-centric serialization | 16 | ready |
| 482 | TS-XMLAUTO | FOR XML AUTO | Infer nesting from table order | 16 | ready |

### Binary and search features

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 483 | TS-COMPRESS | COMPRESS | Estimate compression benefit and CPU cost | 24 | ready |
| 484 | TS-DECOMPRESS | DECOMPRESS | Restore original bytes and declared type | 20 | ready |
| 485 | TS-BASE64_ENCODE | BASE64_ENCODE | Transport bytes in text | 20 | ready |
| 486 | TS-BASE64_DECODE | BASE64_DECODE | Validate padding and recover bytes | 20 | ready |
| 487 | TS-HASH | HASHBYTES | Choose canonical representations for change detection | 40 | ready |
| 488 | TS-CHECKSUM | CHECKSUM | Interpret fast checksums under collation | 20 | ready |
| 489 | TS-BINARY_CHECKSUM | BINARY_CHECKSUM | Compare byte-sensitive change signals | 20 | ready |
| 490 | TS-HIERARCHYID | Hierarchyid | Represent paths and subtree membership | 40 | tree |
| 491 | TS-HIERMOVE | Hierarchyid sibling allocation and reparenting | Preserve path uniqueness during moves | 40 | tree |
| 492 | TS-GEOMETRY | Geometry | Model planar coordinates and distance | 40 | spatial |
| 493 | TS-GEOGRAPHY | Geography | Use geodetic distances and compatible SRIDs | 40 | spatial |
| 494 | TS-SPATIALJOIN | Spatial predicates | Classify containment, intersections and nearest sites | 40 | spatial |
| 495 | TS-FULLTEXT | Full-text catalogs and indexes | Assess language-aware tokenization | 40 | fts |
| 496 | TS-CONTAINS | CONTAINS | Distinguish token prefix and proximity matching | 40 | fts |
| 497 | TS-FREETEXT | FREETEXT | Assess meaning-oriented word matches | 24 | fts |
| 498 | TS-FTTABLE | CONTAINSTABLE | Interpret ranked term matches | 24 | fts |
| 499 | TS-FREETABLE | FREETEXTTABLE | Join ranked semantic word results | 20 | fts |

### Vector search

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 500 | TS-VECTOR | VECTOR data type | Maintain consistent embedding dimension and provenance | 40 | vector |
| 501 | TS-VECTOR_DISTANCE | VECTOR_DISTANCE | Interpret cosine Euclidean and dot measures | 40 | vector |
| 502 | TS-VECTOR_NORM | VECTOR_NORM | Assess vector magnitude | 20 | vector |
| 503 | TS-VECTOR_NORMALIZE | VECTOR_NORMALIZE | Control normalization before comparison | 20 | vector |
| 504 | TS-VECTORPROPERTY | VECTORPROPERTY | Inspect vector dimensions | 12 | vector |
| 505 | TS-VECTORSEARCH | Approximate vector search and vector indexes | Balance recall with search cost | 40 | preview |

### Graph data and traversal

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 506 | TS-NODE | Graph node tables | Model entity identity separately from relational keys | 40 | graph |
| 507 | TS-EDGE | Graph edge tables | Preserve relationship direction and attributes | 40 | graph |
| 508 | TS-MATCHGRAPH | MATCH graph patterns | Read paths across graph relations | 40 | graph |
| 509 | TS-SHORTEST | SHORTEST_PATH | Interpret minimum hop paths | 40 | graph |
| 510 | TS-GRAPHPATH | LAST_NODE | Correlate endpoints of path patterns | 20 | graph |

Exit sets · A-8fc4fb7ed44f56, A-bae4f55e29b466, A-e26e9b730144e1

## 15 · Catalog and runtime introspection


### Metadata resolution

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 511 | TS-CATALOG | System catalog views | Join tables, schemas and columns by internal identifiers | 40 | ready |
| 512 | TS-INFORMATION | INFORMATION_SCHEMA | Understand portable metadata limits | 20 | ready |
| 513 | TS-DB_ID | DB_ID | Resolve database identifiers | 16 | ready |
| 514 | TS-DB_NAME | DB_NAME | Map database IDs to visible names | 16 | ready |
| 515 | TS-ORIGINAL_DB_NAME | ORIGINAL_DB_NAME | Distinguish login and current database | 12 | ready |
| 516 | TS-DATABASEPROPERTYEX | DATABASEPROPERTYEX | Inspect database options and access mode | 20 | ready |
| 517 | TS-SERVERPROPERTY | SERVERPROPERTY | Determine edition and capability gates | 20 | ready |
| 518 | TS-VERSION | @@VERSION | Interpret build strings | 12 | ready |
| 519 | TS-SCHEMA_ID | SCHEMA_ID | Resolve schema-local scope | 16 | ready |
| 520 | TS-SCHEMA_NAME | SCHEMA_NAME | Reconstruct object names from schema IDs | 16 | ready |
| 521 | TS-OBJECT_ID | OBJECT_ID | Verify object name and type | 40 | ready |
| 522 | TS-OBJECT_NAME | OBJECT_NAME | Resolve an object ID in the right database | 16 | ready |
| 523 | TS-OBJECT_SCHEMA_NAME | OBJECT_SCHEMA_NAME | Disambiguate like-named objects | 16 | ready |
| 524 | TS-OBJECT_DEFINITION | OBJECT_DEFINITION | Inspect visible module text | 20 | ready |
| 525 | TS-OBJECTPROPERTY | OBJECTPROPERTY | Inspect object flags | 20 | ready |
| 526 | TS-OBJECTPROPERTYEX | OBJECTPROPERTYEX | Handle variant-valued object attributes | 16 | ready |
| 527 | TS-PARSENAME | PARSENAME | Separate multipart identifiers | 16 | ready |
| 528 | TS-COL_NAME | COL_NAME | Resolve a column by internal ID | 16 | ready |
| 529 | TS-COL_LENGTH | COL_LENGTH | Interpret declared column bytes | 20 | ready |
| 530 | TS-COLUMNPROPERTY | COLUMNPROPERTY | Classify generated and nullable properties | 20 | ready |
| 531 | TS-TYPE_ID | TYPE_ID | Resolve a named data type | 16 | ready |
| 532 | TS-TYPE_NAME | TYPE_NAME | Interpret user and system type metadata | 16 | ready |
| 533 | TS-TYPEPROPERTY | TYPEPROPERTY | Inspect type precision scale and length | 16 | ready |
| 534 | TS-SQL_VARIANT_PROPERTY | SQL_VARIANT_PROPERTY | Inspect the base type of a variant | 16 | type |
| 535 | TS-INDEX_COL | INDEX_COL | Resolve index key positions | 16 | ready |
| 536 | TS-INDEXKEY_PROPERTY | INDEXKEY_PROPERTY | Inspect key sort direction | 16 | ready |
| 537 | TS-INDEXPROPERTY | INDEXPROPERTY | Inspect index attributes | 20 | ready |
| 538 | TS-STATS_DATE | STATS_DATE | Track statistics freshness | 16 | ready |
| 539 | TS-FILE_IDEX | FILE_IDEX | Resolve a logical database file | 12 | ready |
| 540 | TS-FILE_NAME | FILE_NAME | Map a file ID to its logical name | 12 | ready |
| 541 | TS-FILEPROPERTY | FILEPROPERTY | Distinguish allocated pages from used pages | 20 | ready |
| 542 | TS-FILEGROUP_ID | FILEGROUP_ID | Resolve filegroup identity | 12 | ready |
| 543 | TS-FILEGROUP_NAME | FILEGROUP_NAME | Map storage placement to a database | 12 | ready |
| 544 | TS-FILEGROUPPROPERTY | FILEGROUPPROPERTY | Inspect default and read-only filegroups | 16 | ready |
| 545 | TS-ASSEMBLYPROPERTY | ASSEMBLYPROPERTY | Inspect managed assembly metadata | 12 | assembly |
| 546 | TS-STATSPROP | sys.dm_db_stats_properties | Distinguish modification and sampled row counts | 20 | ready |
| 547 | TS-COLUMNSMETA | Result-set metadata discovery | Determine names types and nullability before consumption | 24 | ready |
| 548 | TS-DEPS | Expression dependencies | Trace referenced entities across modules | 40 | ready |
| 549 | TS-GETANSINULL | GETANSINULL | Interpret legacy default column nullability | 12 | ready |
| 550 | TS-FTPROP | FULLTEXTSERVICEPROPERTY | Verify installation independently of edition | 12 | ready |
| 551 | TS-FTCAT | FULLTEXTCATALOGPROPERTY | Interpret catalog state in a full-text lab | 12 | fts |
| 552 | TS-FTLANG | Full-text language resources | Identify language-specific word breakers | 16 | fts |

### Session state

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 553 | TS-SPID | @@SPID | Identify the current session | 12 | ready |
| 554 | TS-APP_NAME | APP_NAME | Interpret application tags | 12 | ready |
| 555 | TS-HOST_NAME | HOST_NAME | Interpret client host claims safely | 12 | ready |
| 556 | TS-HOST_ID | HOST_ID | Distinguish client process and session identifiers | 12 | ready |
| 557 | TS-CONNECTIONPROPERTY | CONNECTIONPROPERTY | Inspect current transport and authentication | 20 | ready |
| 558 | TS-SESSION_ID | SESSION_ID | Check session identity on builds exposing the function | 12 | newbuild |
| 559 | TS-CURRENT_REQUEST_ID | CURRENT_REQUEST_ID | Separate simultaneous request IDs | 12 | ready |
| 560 | TS-CURRENT_TRANSACTION_ID | CURRENT_TRANSACTION_ID | Relate transaction activity to session state | 16 | ready |
| 561 | TS-SESSION_CONTEXT | SESSION_CONTEXT | Scope typed request metadata to a session | 40 | session |
| 562 | TS-CONTEXT_INFO | CONTEXT_INFO | Interpret legacy binary session metadata | 16 | session |
| 563 | TS-SESSIONPROPERTY | SESSIONPROPERTY | Inspect active SET options | 20 | ready |
| 564 | TS-OPTIONS | @@OPTIONS | Decode session option bits | 20 | ready |
| 565 | TS-LANGUAGE | SET LANGUAGE and @@LANGUAGE | Resolve localized session defaults | 20 | session |
| 566 | TS-DATEFIRST | SET DATEFIRST and @@DATEFIRST | Predict first-day effects on weekday numbering | 20 | session |
| 567 | TS-DATEFORMAT | SET DATEFORMAT | Resolve ambiguous input ordering | 20 | session |
| 568 | TS-MINRV | MIN_ACTIVE_ROWVERSION | Choose a safe incremental boundary | 20 | multi |
| 569 | TS-PROCID | @@PROCID | Identify an executing module | 12 | ddl |

### Server counters and configuration

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 570 | TS-SERVERNAME | @@SERVERNAME | Interpret registered local server identity | 12 | ready |
| 571 | TS-SERVICE | @@SERVICENAME | Identify the connected service | 12 | ready |
| 572 | TS-CONNECTIONS | @@CONNECTIONS | Distinguish cumulative attempts from active sessions | 12 | ready |
| 573 | TS-MAXCONN | @@MAX_CONNECTIONS | Inspect the configured connection ceiling | 12 | ready |
| 574 | TS-MAXPREC | @@MAX_PRECISION | Interpret maximum exact numeric precision | 12 | ready |
| 575 | TS-TEXTSIZE | @@TEXTSIZE | Identify session output length limits | 12 | ready |
| 576 | TS-LANGID | @@LANGID | Identify the active session language ID | 12 | ready |
| 577 | TS-LOCKTIME | @@LOCK_TIMEOUT | Interpret default session lock waits | 12 | ready |
| 578 | TS-PACKSIZE | @@PACKET_SIZE | Inspect negotiated network packet size | 12 | ready |
| 579 | TS-IDLE | @@IDLE | Interpret cumulative idle time | 12 | ready |
| 580 | TS-TIMETICKS | @@TIMETICKS | Interpret platform timing units | 12 | ready |
| 581 | TS-CPU | @@CPU_BUSY | Compute bounded CPU activity deltas | 12 | ready |
| 582 | TS-IOBUSY | @@IO_BUSY | Distinguish cumulative I/O activity from query latency | 12 | ready |
| 583 | TS-TOTALREAD | @@TOTAL_READ | Interpret physical disk read counters | 12 | ready |
| 584 | TS-TOTALWRITE | @@TOTAL_WRITE | Separate physical writes from row modifications | 12 | ready |
| 585 | TS-TOTALERRORS | @@TOTAL_ERRORS | Recognize disk error counter scope | 12 | ready |
| 586 | TS-RECEIVED | @@PACK_RECEIVED | Track incoming network counters | 12 | ready |
| 587 | TS-SENT | @@PACK_SENT | Track outgoing network counters | 12 | ready |
| 588 | TS-PACKERR | @@PACKET_ERRORS | Differentiate network and SQL errors | 12 | ready |
| 589 | TS-CURSORROWS | @@CURSOR_ROWS | Interpret asynchronous and dynamic cursor counts | 12 | ddl |
| 590 | TS-CURSORSTATUS | CURSOR_STATUS | Test cursor existence and lifecycle | 16 | ddl |
| 591 | TS-NESTLEVEL | @@NESTLEVEL | Track procedure call depth | 12 | ddl |
| 592 | TS-NESTEDTRIG | TRIGGER_NESTLEVEL | Bound trigger recursion | 16 | ddl |
| 593 | TS-EVENTDATA | EVENTDATA | Read event metadata in a DDL trigger | 20 | instance |
| 594 | TS-UPDATECOL | UPDATE trigger predicate | Distinguish a targeted column from a changed value | 20 | ddl |
| 595 | TS-COLUMNSUPDATED | COLUMNS_UPDATED | Decode multi-column update masks | 20 | ddl |

Exit sets · A-444c2ec004b499, A-e6a6907f748f10, A-85862989edb353

## 16 · Physical design


### Rowstore layouts

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 596 | TS-HEAP | Heaps | Evaluate unordered storage and forwarded rows | 40 | index |
| 597 | TS-BTREE | B+ tree navigation | Relate root branches and leaves to ordered traversal | 40 | index |
| 598 | TS-CLUSTER | Clustered indexes | Choose narrow stable clustering keys | 40 | index |
| 599 | TS-NC | Nonclustered indexes | Trace row locators to heap or clustered storage | 40 | index |
| 600 | TS-UQINDEX | Unique indexes | Enforce uniqueness through physical design | 40 | index |
| 601 | TS-COMPOSITEIDX | Composite indexes | Align key prefixes with predicates | 40 | index |
| 602 | TS-DIRECTION | Index key direction | Match mixed sort requirements | 40 | index |
| 603 | TS-INCLUDE | Included columns | Cover projected payload without widening search keys | 40 | index |
| 604 | TS-COVER | Covering indexes | Balance lookup avoidance and write cost | 40 | index |
| 605 | TS-FILTERED | Filtered indexes | Represent a stable subset with selective predicates | 40 | index |
| 606 | TS-COMPUTEDIDX | Computed column indexes | Assess expression determinism and precision | 40 | index |
| 607 | TS-INDEXEDVIEW | Indexed views | Balance materialization costs and read reuse | 40 | index |
| 608 | TS-FILL | Fill factor and page splits | Plan free space for measured insert patterns | 40 | index |
| 609 | TS-COMPRESSION | Row compression | Estimate compact row storage | 40 | index |
| 610 | TS-PAGECOMPRESS | Page compression | Evaluate prefix and dictionary reuse | 40 | index |

### Columnar and specialized indexes

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 611 | TS-COLUMNSTORE | Columnstore architecture | Relate compression and rowgroups to analytical workloads | 40 | index |
| 612 | TS-CCI | Clustered columnstore | Design an analytic base layout | 40 | index |
| 613 | TS-NCCI | Nonclustered columnstore | Balance hybrid read and maintenance costs | 40 | index |
| 614 | TS-SEGMENTS | Segment elimination | Assess segment ranges against filters | 40 | index |
| 615 | TS-DELTASTORE | Delta stores and tuple mover | Diagnose undersized compressed groups | 40 | index |
| 616 | TS-XMLINDEX | Primary and secondary XML indexes | Relate path access to index choice | 40 | xmlLab |
| 617 | TS-SPATIALINDEX | Spatial indexes | Measure candidate reduction and residual tests | 40 | spatial |
| 618 | TS-MEMORY | Memory-optimized tables | Evaluate durability modes and memory budget | 40 | memory |
| 619 | TS-HASHIDX | Hash indexes | Size buckets for equality access | 40 | memory |

### Partitioning and upkeep

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 620 | TS-FILEGROUP | Filegroups and data files | Plan logical and physical placement | 40 | partition |
| 621 | TS-PF | Partition functions | Assign exact boundary values to ranges | 40 | partition |
| 622 | TS-PS | Partition schemes | Map partitions onto filegroups | 40 | partition |
| 623 | TS-PARTITIONFN | $PARTITION | Inspect partition membership | 20 | partition |
| 624 | TS-ALIGN | Aligned indexes | Coordinate unique keys and partition keys | 40 | partition |
| 625 | TS-SWITCH | Partition switching | Validate metadata-only movement requirements | 40 | partition |
| 626 | TS-SLIDING | Sliding window retention | Plan split switch and merge cycles | 40 | partition |
| 627 | TS-ELIMINATE | Partition elimination | Verify pruning from actual plans | 40 | partition |
| 628 | TS-FRAGMENT | Fragmentation and page density | Distinguish page packing from logical fragmentation | 40 | index |
| 629 | TS-REORG | Index reorganization | Choose incremental maintenance based on evidence | 40 | index |
| 630 | TS-REBUILD | Offline index rebuild | Budget locks log use and storage | 40 | index |
| 631 | TS-ONLINE | Online index creation and rebuild | Assess blocking phases and edition requirements | 40 | edition |
| 632 | TS-RESUMABLE | Resumable index operations | Plan pause resume and cleanup | 24 | edition |

Exit sets · A-d5c3cca13ce466, A-faa1fecdf208df, A-7d3f0905bb8369

## 17 · Execution and optimization


### Plan interpretation

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 633 | TS-EST | Estimated execution plans | Interpret optimizer predictions without running a workload | 40 | work |
| 634 | TS-ACTUAL | Actual execution plans | Compare runtime counters across operators | 40 | work |
| 635 | TS-IO | STATISTICS IO | Separate logical and physical read counts | 40 | work |
| 636 | TS-TIMING | STATISTICS TIME | Separate compilation CPU and elapsed time | 40 | work |
| 637 | TS-SCAN | Table and index scans | Evaluate scan cost against returned fraction | 40 | work |
| 638 | TS-SEEK | Index seeks | Separate access predicates from residual filters | 40 | work |
| 639 | TS-LOOKUP | Key and RID lookups | Estimate repeated base-row access | 40 | work |
| 640 | TS-LOOPS | Nested loops | Relate outer cardinality to repeated probes | 40 | work |
| 641 | TS-MERGEJOIN | Merge join algorithm | Evaluate sorted input costs and duplicate handling | 40 | work |
| 642 | TS-HASHJOIN | Hash join algorithm | Analyze build-side size and probe cost | 40 | work |
| 643 | TS-ADAPTIVE | Adaptive joins | Interpret runtime switching thresholds | 40 | edition |
| 644 | TS-SORT | Sort operators | Associate order requirements with materialization cost | 40 | work |
| 645 | TS-STREAMAGG | Stream aggregates | Recognize ordered grouping opportunities | 40 | work |
| 646 | TS-HASHAGG | Hash aggregates | Relate distinct groups to memory needs | 40 | work |
| 647 | TS-SPOOL | Eager and lazy spools | Interpret intermediate reuse and rewinds | 40 | work |
| 648 | TS-GRANT | Memory grants | Compare estimated need and actual use | 40 | work |
| 649 | TS-SPILL | Tempdb spills | Connect workfile pressure to poor estimates | 40 | work |
| 650 | TS-PARALLEL | Parallel exchanges and MAXDOP | Read exchange distribution and worker skew | 40 | work |
| 651 | TS-BATCHMODE | Batch mode versus row mode | Evaluate columnstore batch processing | 40 | work |

### Selectivity and rewrites

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 652 | TS-SARG | SARGability | Preserve usable search arguments | 40 | work |
| 653 | TS-IMPLICITPLAN | Implicit conversion costs | Locate type conversion on access columns | 40 | work |
| 654 | TS-LIKEPLAN | Prefix and substring search plans | Assess useful prefix selectivity | 40 | work |
| 655 | TS-DATEPLAN | Temporal search optimization | Align interval bounds with index order | 40 | work |
| 656 | TS-CE | Cardinality estimation | Compare estimated and actual row flow | 40 | work |
| 657 | TS-STATS | Statistics histograms | Interpret steps and leading key boundaries | 40 | work |
| 658 | TS-DENSITY | Density vectors | Assess multi-column average selectivity | 40 | work |
| 659 | TS-STATSUPDATE | Statistics maintenance | Choose sampling and refresh policies | 40 | index |
| 660 | TS-SKEWPLAN | Skew and correlated predicates | Contrast rare and dominant populations | 40 | work |
| 661 | TS-GOAL | Row goals | Explain first-row versus throughput optimization | 40 | work |
| 662 | TS-REWRITE | Equivalent query rewrites | Prove result equivalence before timing | 40 | work |

### Plan reuse and monitoring

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 663 | TS-CACHE | Plan cache and reuse | Distinguish reusable and one-off shapes | 40 | work |
| 664 | TS-SNIFF | Parameter sniffing | Relate compile inputs to runtime skew | 40 | work |
| 665 | TS-RECOMPILE | Recompilation | Trade compilation time for input-specific plans | 40 | work |
| 666 | TS-HINTS | Query and table hints | Evaluate targeted overrides with exit criteria | 40 | work |
| 667 | TS-PSP | Parameter-sensitive plan optimization | Inspect eligible dispatcher variants | 40 | work |
| 668 | TS-OPPO | Optional parameter plan optimization | Recognize dynamic optional predicates | 40 | work |
| 669 | TS-INLINING | Scalar UDF inlining | Evaluate eligibility and plan transformation | 40 | work |
| 670 | TS-DEFERRED | Table variable deferred compilation | Relate first-execution cardinality to plan reuse | 40 | work |
| 671 | TS-INTERLEAVE | Interleaved execution | Assess cardinality corrections for table functions | 40 | work |
| 672 | TS-FEEDBACK | Memory grant feedback | Analyze grant adaptation across repeated executions | 40 | edition |
| 673 | TS-QS | Query Store capture | Plan capture policy and size limits | 40 | qs |
| 674 | TS-QSRUNTIME | Query Store runtime intervals | Compare weighted observations across windows | 40 | qs |
| 675 | TS-QSFORCE | Plan forcing | Identify regressions and monitor forcing failures | 40 | qs |
| 676 | TS-QSHINTS | Query Store hints | Control plan behavior without changing application text | 40 | qs |
| 677 | TS-AUTOTUNE | Automatic plan correction | Evaluate automatic regression responses | 40 | edition |
| 678 | TS-DMV | Dynamic management views | Distinguish current state from cumulative counters | 40 | trace |
| 679 | TS-WAITS | Wait statistics | Attribute waits using scoped deltas | 40 | trace |
| 680 | TS-MISSING | Missing index recommendations | Consolidate overlapping suggestions | 40 | trace |
| 681 | TS-XE | Extended Events | Scope low-volume diagnostics with retention limits | 40 | trace |
| 682 | TS-BENCHMARK | Repeatable performance experiments | Control input distribution cache state and load | 40 | work |

Exit sets · A-d89c7a0ee09bb1, A-50641898c76d8b, A-96883c27d63e2a

## 18 · Security and governance


### Principals and permissions

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 683 | TS-AUTH | Windows authentication and logins | Separate server authentication from database access | 40 | security |
| 684 | TS-DBUSER | Database users | Map database identities to logins or contained principals | 40 | security |
| 685 | TS-ROLE | Database roles | Assign permissions through minimal memberships | 40 | security |
| 686 | TS-GRANTPERM | GRANT | Scope permissions to the smallest securable | 40 | security |
| 687 | TS-DENY | DENY | Reason about explicit denial and exceptions | 40 | security |
| 688 | TS-REVOKE | REVOKE | Remove direct entries and reevaluate inheritance | 40 | security |
| 689 | TS-CHAINSEC | Ownership chaining | Assess permissions across module boundaries | 40 | security |
| 690 | TS-EXECUTEAS | EXECUTE AS and REVERT | Bound impersonation lifetime | 40 | security |
| 691 | TS-SIGNING | Module signing | Delegate narrowly scoped access | 40 | security |
| 692 | TS-LEASTPRIV | Effective least privilege | Verify useful access and expected denials | 40 | security |

### Identity inspection

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 693 | TS-SYSTEM_USER | SYSTEM_USER | Identify the current security context | 16 | ready |
| 694 | TS-ORIGINAL_LOGIN | ORIGINAL_LOGIN | Resolve the original login after impersonation | 16 | security |
| 695 | TS-CURRENT_USER | CURRENT_USER | Identify the active database principal | 16 | ready |
| 696 | TS-SESSION_USER | SESSION_USER | Interpret session user context | 16 | ready |
| 697 | TS-USER_NAME | USER_NAME | Resolve database principal IDs | 16 | ready |
| 698 | TS-USER_ID | USER_ID | Resolve legacy user identifiers | 12 | ready |
| 699 | TS-DATABASE_PRINCIPAL_ID | DATABASE_PRINCIPAL_ID | Resolve database principals by name | 16 | ready |
| 700 | TS-SUSER_SNAME | SUSER_SNAME | Resolve a security identifier to login context | 16 | ready |
| 701 | TS-SUSER_SID | SUSER_SID | Compare login identity by SID | 16 | ready |
| 702 | TS-SUSER_ID | SUSER_ID | Interpret server principal identifiers | 12 | ready |
| 703 | TS-SUSER_NAME | SUSER_NAME | Look up a server principal by ID | 12 | ready |
| 704 | TS-IS_MEMBER | IS_MEMBER | Check current token membership | 16 | ready |
| 705 | TS-IS_ROLEMEMBER | IS_ROLEMEMBER | Evaluate a database role relationship | 20 | ready |
| 706 | TS-IS_SRVROLEMEMBER | IS_SRVROLEMEMBER | Check server role membership limits | 16 | ready |
| 707 | TS-HAS_PERMS_BY_NAME | HAS_PERMS_BY_NAME | Probe one effective permission | 40 | ready |
| 708 | TS-PERMISSIONS | fn_my_permissions | Inventory effective permissions on a securable | 24 | ready |
| 709 | TS-LOGINPROPERTY | LOGINPROPERTY | Interpret non-sensitive login policy metadata in a fictional snapshot | 16 | policy |
| 710 | TS-LEGACYPERM | PERMISSIONS | Recognize legacy permission bitmaps and modern replacements | 12 | ready |
| 711 | TS-BUILTINPERM | fn_builtin_permissions | Relate permission names to securable classes | 20 | ready |

### Data protection

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 712 | TS-RLS | Row-level security | Model predicate-based tenant separation | 40 | security |
| 713 | TS-MASK | Dynamic data masking | Separate presentation controls from access controls | 40 | security |
| 714 | TS-CLASSIFICATION | Data classification | Attach business sensitivity metadata | 20 | security |
| 715 | TS-AUDIT | Database audit | Define minimal auditable actions and retention | 40 | trace |
| 716 | TS-ENCRYPTCELL | Symmetric column encryption | Plan key hierarchy and session key lifetime | 40 | security |
| 717 | TS-ALWAYS | Always Encrypted | Separate client and engine trust boundaries | 40 | client |
| 718 | TS-TDE | Transparent data encryption | Evaluate at-rest coverage and key recovery | 40 | edition |
| 719 | TS-INJECT | Injection prevention | Separate data binding from identifier allowlists | 40 | security |
| 720 | TS-LEDGER | Ledger tables | Evaluate tamper evidence and external digest custody | 40 | ledger |

Exit sets · A-88b800871b0f21, A-1fbe5e902a1609, A-1207ae36654dbb

## 19 · Reliability and administration


### Storage and recoverability

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 721 | TS-TXLOG | Transaction log structure | Relate log records to crash recovery | 40 | instance |
| 722 | TS-VLF | Virtual log files and growth | Evaluate growth increments and reuse waits | 40 | instance |
| 723 | TS-SIMPLE | Simple recovery model | Plan full-backup exposure and log reuse | 40 | instance |
| 724 | TS-FULLMODEL | Full recovery model | Establish and preserve the log chain | 40 | instance |
| 725 | TS-BULKMODEL | Bulk-logged recovery | Evaluate minimally logged recovery trade-offs | 40 | instance |
| 726 | TS-RPO | Recovery objectives | Translate business loss and outage tolerances into restore plans | 40 | instance |
| 727 | TS-BACKUP | Full backups | Define a restorable consistent base | 40 | instance |
| 728 | TS-DIFF | Differential backups | Track changes since the differential base | 40 | instance |
| 729 | TS-COPYONLY | Copy-only backups | Preserve the differential base during ad hoc copies | 24 | instance |
| 730 | TS-LOGBACKUP | Transaction log backups | Identify required chain continuity | 40 | instance |
| 731 | TS-TAIL | Tail-log backups | Assess final recoverable changes before restore | 40 | instance |
| 732 | TS-VERIFY | Backup checksums and verification | Separate media checks from recovery drills | 40 | instance |
| 733 | TS-RESTORE | Restore with relocation | Map logical files to isolated destinations | 40 | instance |
| 734 | TS-RECOVERY | Restore sequencing | Choose recovering and nonrecovering states | 40 | instance |
| 735 | TS-PIT | Point-in-time recovery | Map a recovery target to the correct log interval | 40 | instance |
| 736 | TS-BACKUPZIP | Backup compression | Balance compression and resource limits | 20 | edition |
| 737 | TS-BACKUPCRYPT | Backup encryption | Preserve recoverable key custody | 40 | edition |
| 738 | TS-CHECKDB | DBCC CHECKDB | Interpret consistency evidence and recovery choices | 40 | instance |
| 739 | TS-RECOVERYTEST | Disaster recovery rehearsals | Verify data permissions and time objectives after recovery | 40 | instance |
| 740 | TS-DBSNAP | Database snapshots | Plan a point-in-time read-only view and growth budget | 40 | instance |
| 741 | TS-FILESTREAM | FILESTREAM storage | Evaluate external binary storage lifecycle | 40 | filestream |
| 742 | TS-FILECTX | GET_FILESTREAM_TRANSACTION_CONTEXT | Interpret transactional streaming context | 16 | filestream |

### Operations

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 743 | TS-TEMPDB | Tempdb capacity and contention | Separate version store, temporary objects and workfiles | 40 | instance |
| 744 | TS-FILESIZE | Capacity planning and autogrowth | Forecast data log and temporary demand | 40 | instance |
| 745 | TS-ADR | Accelerated database recovery | Evaluate persistent version storage and rollback | 40 | edition |
| 746 | TS-MAINTENANCE | Maintenance orchestration | Define dependencies, observability and retry boundaries | 40 | instance |
| 747 | TS-AGENT | SQL Server Agent jobs | Design job steps and failure notifications | 40 | edition |
| 748 | TS-HA | Availability groups and failover | Distinguish high availability from recoverable history | 40 | edition |
| 749 | TS-SHIPPING | Log shipping | Analyze standby lag and restore continuity | 40 | edition |
| 750 | TS-REPLICATION | Replication publishing | Evaluate distributor and subscriber boundaries | 40 | edition |
| 751 | TS-CDC | Change data capture | Interpret txlog-driven before and after images | 40 | edition |
| 752 | TS-TRACKING | Change tracking | Maintain synchronization versions and retention windows | 40 | tracking |
| 753 | TS-BROKER | Service Broker queues | Model reliable asynchronous delivery boundaries | 40 | edition |
| 754 | TS-RESOURCE | Resource Governor | Model workload classification and resource pools | 40 | edition |

Exit sets · A-8d5e530b780520, A-ff9cb6e4657a23, A-626b05266c3bea

## 20 · Data engineering


### Historical state

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 755 | TS-PERIOD | System-versioned temporal tables | Design current and history period columns | 40 | history |
| 756 | TS-SYSTEMTIME | FOR SYSTEM_TIME AS OF | Reconstruct a past database state | 40 | history |
| 757 | TS-TEMPRANGE | Temporal range queries | Distinguish overlapping and contained versions | 40 | history |
| 758 | TS-RETENTION | Temporal history retention | Plan cleanup and validation | 40 | history |
| 759 | TS-SCD1 | Type 1 dimensions | Define overwrite behavior for corrections | 40 | history |
| 760 | TS-SCD2 | Type 2 dimensions | Preserve versions and nonoverlapping intervals | 40 | history |
| 761 | TS-BITEMP | Bitemporal modeling | Distinguish business-effective and system-recorded time | 40 | history |

### Ingestion contracts

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 762 | TS-STAGE | Raw landing and lineage | Retain reproducible source identity and original fields | 40 | pipeline |
| 763 | TS-PROFILE | Data quality profiling | Measure completeness, uniqueness and validity separately | 40 | ready |
| 764 | TS-REJECT | Quarantine and reason codes | Capture multiple validation failures per record | 40 | pipeline |
| 765 | TS-ORPHAN | Orphan reconciliation | Separate unresolved keys from malformed identifiers | 40 | ready |
| 766 | TS-MATCH | Entity resolution | Score plausible matches and ambiguous ties | 40 | pairs |
| 767 | TS-IDEMPOTENT | Idempotent loading | Define replay-safe keys and side effects | 40 | pipeline |
| 768 | TS-WATERMARK | Incremental watermarks | Track stable composite high-water boundaries | 40 | pipeline |
| 769 | TS-LATE | Late-arriving facts | Repair earlier periods without duplicating facts | 40 | pipeline |
| 770 | TS-UPSERT | Concurrent upserts | Preserve uniqueness under racing writers | 40 | multi |
| 771 | TS-RECONCILE | Source-to-target controls | Balance accepted rejected and deferred rows | 40 | pipeline |
| 772 | TS-DRIFT | Schema drift | Version field contracts and reject incompatible changes | 40 | pipeline |
| 773 | TS-CHECKSUMLOAD | Change detection | Detect real updates using canonical values | 40 | pipeline |
| 774 | TS-RESTART | Restartable pipelines | Resume from a durable batch boundary | 40 | pipeline |

### Warehousing

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 775 | TS-STAR | Star schema modeling | Separate dimensions facts and grain | 40 | ready |
| 776 | TS-CONFORM | Conformed dimensions | Define shared keys across business processes | 40 | ready |
| 777 | TS-FACTLESS | Factless facts | Measure occurrence and absence independently | 40 | ready |
| 778 | TS-SNAPSHOTFACT | Periodic snapshots | Distinguish balances from flows | 40 | snap |
| 779 | TS-ACCUMULATE | Accumulating snapshots | Track process milestones and open cases | 40 | ready |
| 780 | TS-BRIDGEWEIGHT | Bridge weighting | Allocate facts across many-to-many categories | 40 | weight |
| 781 | TS-ADDITIVITY | Semi-additive measures | Choose valid aggregation axes | 40 | ready |

### External data contracts

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 782 | TS-OPENROWSET | OPENROWSET BULK | Distinguish local file scope from client paths | 40 | file |
| 783 | TS-FORMATFILE | Bulk format files | Map file fields independently of destination order | 24 | file |
| 784 | TS-CSV | CSV quoting and embedded records | Preserve delimited text with embedded separators | 40 | file |
| 785 | TS-EXTERNAL | External table contracts | Assess external schemas and capability limits | 40 | external |

### Backend contracts

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 786 | TS-KEYSET | Keyset pagination | Define stable continuation tokens | 40 | ready |
| 787 | TS-API | Result-set contracts | Specify stable types names and ordering across versions | 40 | ddl |
| 788 | TS-IDEMAPI | Request idempotency | Separate repeated requests from legitimate repeat orders | 40 | multi |
| 789 | TS-QUEUE | Transactional outbox | Coordinate durable state and event publication | 40 | multi |
| 790 | TS-POOL | Connection pooling state | Guard request boundaries under reused sessions | 40 | client |

### Application data access

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 791 | TS-ODBC | ODBC connection lifetime | Specify transaction ownership and bounded command timeouts | 40 | client |
| 792 | TS-BINDINGCLIENT | Driver parameter binding | Preserve SQL types nullability and lengths across driver calls | 40 | client |
| 793 | TS-STREAM | Streaming result consumption | Bound memory for ordered result processing | 40 | client |
| 794 | TS-BATCHBIND | Array binding and batch sizes | Balance network calls against rollback cost | 40 | client |
| 795 | TS-CANCEL | Command cancellation | Check transaction outcome after a client timeout | 40 | client |
| 796 | TS-CONTRACTS | Multiple result sets | Validate response order and consume deferred errors | 40 | client |

Exit sets · A-b8fd7af391620f, A-a0793c4bf6af23, A-1412ee615bd140

## 21 · Business intelligence


### Commerce and finance

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 797 | TS-BOOKINGS | Gross checkout value | Classify orders before cancellations and returns | 40 | ready |
| 798 | TS-REALIZED | Net captured sales | Separate captures from authorizations and credits | 40 | ready |
| 799 | TS-INVOICE | Invoice reconciliation | Reconcile issued totals to tender and frozen lines | 40 | ready |
| 800 | TS-SPLITPAY | Split tender attribution | Allocate captured amounts by payment method | 40 | ready |
| 801 | TS-DECLINE | Payment decline rate | Define attempt-level success and terminal state | 40 | ready |
| 802 | TS-AOV | Average order value | Choose qualifying orders and denominators | 40 | ready |
| 803 | TS-DISCOUNT | Discount leakage | Test effective discount and coupon attribution | 40 | ready |
| 804 | TS-RETURNRATE | Return incidence and severity | Separate returned units from order-level refunds | 40 | ready |
| 805 | TS-MARGIN | Contribution margin | Separate known costs from missing fulfillment expenses | 40 | cost |
| 806 | TS-FXRATE | Currency translation | Apply rates by market and effective period | 40 | ready |
| 807 | TS-BUDGET | Budget variance | Compare performance at a common planning grain | 40 | budget |
| 808 | TS-SHARE | Mix and share of total | Choose the correct retained population for proportions | 40 | ready |
| 809 | TS-GROWTH | Comparable period growth | Compare aligned completed periods | 40 | ready |
| 810 | TS-PARETO | Pareto contribution | Define cumulative share including boundary peers | 40 | ready |

### Customer and campaign measures

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 811 | TS-FUNNEL | Ordered funnel analysis | Define stage order and attribution windows | 40 | ready |
| 812 | TS-ATTRIBUTION | First and last touch attribution | Assign conversions to eligible prior contacts | 40 | ready |
| 813 | TS-LIFT | Campaign incrementality | Distinguish descriptive response from causal lift | 40 | experiment |
| 814 | TS-ROI | Campaign return on spend | Compare attributed net revenue with actual spend | 40 | spend |
| 815 | TS-ABANDON | Basket abandonment | Separate pending from abandoned carts at cutoff | 40 | expiry |
| 816 | TS-RFM | Recency frequency and monetary segmentation | Score comparable active populations | 40 | ready |
| 817 | TS-LOYALTY | Loyalty liability | Track point balances and redemption assumptions | 40 | points |
| 818 | TS-MRR | Monthly recurring revenue | Align active subscription terms to month boundaries | 40 | ready |
| 819 | TS-CHANGES | Subscription movement bridge | Separate new lost expanded and contracted value | 40 | plans |

### Operations and workforce

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 820 | TS-ONTIME | On-time delivery | Define due populations and late open shipments | 40 | ready |
| 821 | TS-FILLRATE | Unit fill rate | Reconcile explicit splits with implicit complete shipments | 40 | ready |
| 822 | TS-TURNOVER | Inventory turnover | Compare dispatch to average inventory at aligned grain | 40 | snap |
| 823 | TS-STOCKOUT | Stockout duration | Bound time below reorder threshold | 40 | stocktime |
| 824 | TS-SUPPLIER | Supplier reliability | Compare quoted and realized lead times | 40 | ready |
| 825 | TS-SLA | Support SLA compliance | Treat open cases as censored at an evaluation cutoff | 40 | sla |
| 826 | TS-FRAUD | Fraud detection performance | Separate flagged activity from confirmed loss | 40 | labels |
| 827 | TS-HEADCOUNT | Point-in-time headcount | Resolve effective employment intervals | 40 | ready |
| 828 | TS-COMP | Compensation progression | Align raises with employment and reporting periods | 40 | ready |
| 829 | TS-ABSENCE | Attendance and utilization | Distinguish missing shifts from zero minutes | 40 | schedule |

Exit sets · A-f7a6fadf8a68dc, A-f3807451b2cfd9, A-adf4b1449a6592

## 22 · Applied statistics and data science


### Customer lifecycle

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 830 | TS-COHORT | Cohort construction | Anchor membership to a reproducible first event | 40 | ready |
| 831 | TS-RETENTIONCURVE | Retention curves | Align cohort ages and observable periods | 40 | ready |
| 832 | TS-CHURN | Churn and reactivation | Define inactive thresholds and return events | 40 | ready |
| 833 | TS-SURVIVAL | Survival risk sets | Measure event-free exposure and censoring | 40 | ready |
| 834 | TS-LTV | Observed customer lifetime value | Aggregate net value over a fixed observation horizon | 40 | ready |
| 835 | TS-SEGMENTCHANGE | Segment transition matrices | Trace movement between consecutive effective attributes | 40 | ready |
| 836 | TS-BASKET | Market basket affinity | Compute support confidence and lift on distinct baskets | 40 | ready |
| 837 | TS-RECOMMEND | Recommendation candidate ranking | Exclude previous purchases and rank by past affinity | 40 | recommend |

### Time series

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 838 | TS-TREND | Trend decomposition | Separate long-run drift from recurring variation | 40 | ready |
| 839 | TS-SEASON | Seasonal indices | Compare equivalent calendar units across years | 40 | ready |
| 840 | TS-MOVING | Weighted moving averages | Normalize weights over observed windows | 40 | ready |
| 841 | TS-EWMA | Exponentially weighted smoothing | Propagate a stateful estimate in temporal order | 40 | ready |
| 842 | TS-ANOMALY | Time-series anomaly flags | Bound expected variation using past windows | 40 | ready |
| 843 | TS-FORECAST | Forecast backtesting | Use rolling origins and honest horizons | 40 | ready |
| 844 | TS-ACCURACY | Forecast error metrics | Compare absolute squared and relative error | 40 | ready |

### Statistical features

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 845 | TS-MEDIAN | Median and interquartile range | Interpret robust location and spread | 40 | ready |
| 846 | TS-OUTLIERS | Outlier treatment and winsorization | Preserve flags alongside capped measures | 40 | ready |
| 847 | TS-ZSCORE | Standard scores | Scale within the intended population | 40 | ready |
| 848 | TS-MINMAX | Min-max scaling | Normalize against fixed training ranges | 40 | ready |
| 849 | TS-CORRELATION | Pearson correlation | Use complete observation pairs and inspect degeneracy | 40 | ready |
| 850 | TS-COV | Covariance | Match sample and population denominators | 40 | ready |
| 851 | TS-REGRESSION | Simple linear regression summaries | Compute sufficient statistics and inspect residuals | 40 | ready |
| 852 | TS-SAMPLING | Random sampling | Distinguish page-level sampling from independent rows | 40 | ready |
| 853 | TS-STRATA | Stratified sampling | Preserve small subgroups with explicit weights | 40 | ready |
| 854 | TS-ABTEST | Experimental group balance | Check allocation ratios and baseline balance | 40 | experiment |
| 855 | TS-UNCERTAINTY | Confidence intervals | Represent sampling uncertainty and effective counts | 40 | experiment |
| 856 | TS-IMPUTE | Missing-value imputation | Keep missingness flags and reference populations | 40 | ready |
| 857 | TS-FEATURES | Point-in-time feature construction | Restrict each feature to information available at scoring | 40 | ready |
| 858 | TS-SPLIT | Training and evaluation partitions | Avoid leakage across time and repeated entities | 40 | ready |
| 859 | TS-CONFUSION | Classification confusion matrix | Reconcile predicted and labeled populations | 40 | labels |
| 860 | TS-PRECISION | Precision and recall | Evaluate asymmetric false positive and false negative costs | 40 | labels |
| 861 | TS-THRESHOLD | Threshold trade-offs and ROC analysis | Sweep cutoffs with tie-aware rates | 40 | labels |
| 862 | TS-DRIFTMETRIC | Distribution drift | Compare stable bins across observed periods | 40 | ready |
| 863 | TS-PRIVACY | Small-cell disclosure controls | Assess suppression and differencing risk | 40 | privacy |

Exit sets · A-d59337b195dd2c, A-e98e9ae2351073, A-0384f02ae40008
