# Learning sequence

Use positions for order, IDs for persistence. Read prerequisites transitively. All practical tasks require executable T-SQL. Study [orientation](../reference/optional_theory/README.md) independently. Gated topics require verified environments. Earlier dependent knowledge may be supplied by a separately approved lab. No later concept is a hidden requirement.

| Module | Positions | Concepts | Directly supported | Individual slots | Total slots in wave |
|---|---|---:|---:|---:|---:|
| 01 · Foundations and retrieval | 1–20 | 20 | 20 | 496 | 1,008 |
| 02 · Predicates and logic | 21–53 | 33 | 33 | 1,032 | 2,432 |
| 03 · Types and decisions | 54–82 | 29 | 27 | 916 | 2,316 |
| 04 · Text processing | 83–127 | 45 | 41 | 1,212 | 3,092 |
| 05 · Numeric computation | 128–159 | 32 | 32 | 648 | 2,088 |
| 06 · Time and calendars | 160–196 | 37 | 37 | 960 | 2,720 |
| 07 · Grouped analysis | 197–229 | 33 | 27 | 1,088 | 2,488 |
| 08 · Relationships and sets | 230–264 | 35 | 32 | 1,348 | 3,028 |
| 09 · Windows and advanced shapes | 265–302 | 38 | 35 | 1,484 | 3,044 |
| 10 · Data modeling and DDL | 303–340 | 38 | 7 | 1,316 | 3,036 |
| 11 · Mutations and working sets | 341–368 | 28 | 13 | 1,012 | 2,292 |
| 12 · Programmability | 369–415 | 47 | 0 | 1,332 | 3,372 |
| 13 · Concurrency | 416–444 | 29 | 0 | 1,104 | 2,504 |
| 14 · Documents and specialized types | 445–501 | 57 | 27 | 1,956 | 4,436 |
| 15 · Catalog and runtime introspection | 502–586 | 85 | 66 | 1,392 | 5,112 |
| 16 · Physical design | 587–623 | 37 | 0 | 1,444 | 3,004 |
| 17 · Execution and optimization | 624–673 | 50 | 0 | 2,000 | 4,320 |
| 18 · Security and governance | 674–711 | 38 | 17 | 1,068 | 2,708 |
| 19 · Reliability and administration | 712–745 | 34 | 0 | 1,300 | 2,820 |
| 20 · Data engineering | 746–787 | 42 | 8 | 1,664 | 3,584 |
| 21 · Business intelligence | 788–820 | 33 | 21 | 1,320 | 2,760 |
| 22 · Applied statistics and data science | 821–854 | 34 | 27 | 1,360 | 2,960 |

Sample each individual set and then its due cumulative sets in increasing scope. The first advanced revisit unlocks after position 20. The manifest is sorted by release position. End-of-module integration comes before adjacent-module transfer and spaced recall. The last wave adds six enterprise portfolios outside the table.

Revision reuses the previous module with new anchors from the current module. At lags 3, 7 and 15 modules it adds representative earlier anchors. The final revision also covers the graduating module. Rotate business contexts and require synthesis, not replay.

## Enterprise wave

- F-03 · Fulfillment and service
- F-01 · Commercial close
- F-02 · Lifecycle and marketing
- F-04 · Decision quality
- F-05 · Operational resilience
- F-06 · Enterprise reporting

## 01 · Foundations and retrieval


### Result shape

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 1 | TS-SELECT | SELECT | Construct a single result from supplied scalar values | 12 | ready |
| 2 | TS-LITERAL | Literal values | Distinguish text, Unicode and numeric constants | 20 | ready |
| 3 | TS-SOURCE | FROM | Identify the source and scope of a table reference | 12 | ready |
| 4 | TS-PROJECT | Column selection | Control returned fields and their sequence | 24 | ready |
| 5 | TS-ALIAS | Column aliases | Name output expressions without renaming stored columns | 20 | ready |
| 6 | TS-TA | Table aliases | Resolve qualified columns within a source scope | 16 | ready |
| 7 | TS-DISTINCT | DISTINCT | Define uniqueness across the projected tuple | 32 | ready |

### Scalar expressions

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 8 | TS-EXPR | Scalar expressions | Combine row-dependent outputs with typed fixed values | 16 | ready |

### Result shape

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 9 | TS-ORDER | ORDER BY | Specify sort direction and preserve result order | 32 | ready |
| 10 | TS-TIES | Deterministic tie breaking | Complete a sort key with stable identity | 32 | ready |
| 11 | TS-TOP | TOP | Bound ordered row counts and percentages | 40 | ready |
| 12 | TS-WITHTIES | TOP WITH TIES | Include all boundary peers | 24 | ready |
| 13 | TS-PAGE | OFFSET and FETCH | Define stable ordered page slices | 40 | ready |

### Scalar expressions

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 14 | TS-ARITH | Arithmetic precedence | Control multiplication and addition grouping | 24 | ready |
| 15 | TS-ADD | Addition | Distinguish numeric addition from string concatenation | 20 | ready |
| 16 | TS-UNARY | Unary signs | Distinguish negation from subtraction | 12 | ready |
| 17 | TS-SUBTRACT | Subtraction | Track signed monetary differences | 20 | ready |
| 18 | TS-MULTIPLY | Multiplication | Extend unit prices to quantities | 40 | ready |
| 19 | TS-DIVIDE | Division | Preserve fractional results and detect zero divisors | 40 | ready |
| 20 | TS-MOD | Modulo | Interpret remainders for cyclic assignment | 20 | ready |

Exit sets · A-15d3960cf02f90

## 02 · Predicates and logic


### Row selection

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 21 | TS-WHERE | WHERE | Restrict rows using predicates | 40 | ready |
| 22 | TS-EQ | Equality | Match exact domain values | 40 | ready |
| 23 | TS-NE | Inequality | Exclude a specific known value | 40 | ready |
| 24 | TS-GT | Greater than | Model exclusive lower thresholds | 16 | ready |
| 25 | TS-GE | Greater than or equal | Model inclusive lower thresholds | 16 | ready |
| 26 | TS-LT | Less than | Model exclusive upper limits | 16 | ready |
| 27 | TS-LE | Less than or equal | Model inclusive upper limits | 16 | ready |
| 28 | TS-AND | AND | Require simultaneous conditions | 40 | ready |
| 29 | TS-OR | OR | Accept alternative conditions | 40 | ready |
| 30 | TS-NOT | NOT | Negate a complete predicate | 40 | ready |
| 31 | TS-LOGIC | Logical precedence | Separate conjunction and disjunction scopes | 40 | ready |
| 32 | TS-DEMORGAN | De Morgan transformations | Preserve logical equivalence under negation | 24 | ready |
| 33 | TS-BETWEEN | BETWEEN | Test inclusive intervals | 40 | ready |
| 34 | TS-OUTSIDE | NOT BETWEEN | Express the complement of a closed interval | 20 | ready |
| 35 | TS-IN | IN | Model finite membership | 40 | ready |

### Missing information

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 36 | TS-NULL | NULL semantics | Separate unknown from zero and empty strings | 20 | ready |
| 37 | TS-ISNULLPRED | IS NULL | Identify missing values explicitly | 20 | ready |
| 38 | TS-NOTNULL | IS NOT NULL | Separate present values from missing values | 20 | ready |
| 39 | TS-UNKNOWN | Three-valued logic | Predict TRUE FALSE UNKNOWN across compounds | 40 | ready |
| 40 | TS-NULLMATH | NULL propagation | Trace unknown scalar operands | 40 | ready |
| 41 | TS-NOTIN | NOT IN | Account for nullable list members and probes | 40 | ready |
| 42 | TS-NULLSAFE | IS DISTINCT FROM | Compare nullable values with two outcomes | 40 | ready |
| 43 | TS-NULLEQ | IS NOT DISTINCT FROM | Match equal or jointly missing values | 20 | ready |

### Pattern matching

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 44 | TS-LIKE | LIKE | Match variable-length patterns | 40 | ready |
| 45 | TS-NOTLIKE | NOT LIKE | Exclude matching patterns with defined missing-value policy | 40 | ready |
| 46 | TS-WILD | Single-character wildcards | Control fixed-position matching | 20 | ready |
| 47 | TS-BRACKET | Bracket classes and ranges | Constrain individual positions using sets and complements | 24 | ready |
| 48 | TS-ESCAPE | ESCAPE | Match literal pattern metacharacters | 20 | ready |
| 49 | TS-COLLATE | COLLATE | Select comparison semantics for case and accents | 40 | ready |
| 50 | TS-PADDING | Trailing-space comparison | Distinguish padding behavior from stored length | 20 | ready |
| 51 | TS-DATESLICE | Half-open date filtering | Preserve all instants within consecutive periods | 40 | ready |
| 52 | TS-CONDITIONAL | Conditional filters | Combine optional search criteria under explicit NULL policy | 40 | ready |
| 53 | TS-PROCESSING | Logical query processing | Relate filter, projection, distinctness and ordering scopes | 40 | ready |

Exit sets · A-07330810965494, A-e1a35701b965d5, A-f9600543362b42

## 03 · Types and decisions


### Type systems

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 54 | TS-INTEGER | Integer types | Choose a width against signed range and growth | 20 | ready |
| 55 | TS-DECIMAL | DECIMAL and NUMERIC | Budget precision and scale for exact operations | 40 | ready |
| 56 | TS-FLOAT | FLOAT and REAL | Reason about approximation and tolerances | 40 | ready |
| 57 | TS-MONEY | MONEY and SMALLMONEY | Identify fixed currency scale limits | 20 | ready |
| 58 | TS-BIT | BIT | Distinguish true false and absent states | 16 | ready |
| 59 | TS-CHARS | CHAR and VARCHAR | Choose fixed or variable byte storage | 40 | ready |
| 60 | TS-NCHARS | NCHAR and NVARCHAR | Model Unicode length and supplementary characters | 40 | ready |
| 61 | TS-UTF8 | UTF-8 collations | Compare Unicode byte budgets | 24 | ready |
| 62 | TS-BINARY | BINARY and VARBINARY | Preserve bytes through representation changes | 40 | ready |
| 63 | TS-UUID | UNIQUEIDENTIFIER | Track globally distinct surrogate values | 20 | type |
| 64 | TS-VARIANT | SQL_VARIANT | Inspect mixed base types and comparison rules | 20 | type |
| 65 | TS-PRECEDENCE | Data type precedence | Predict implicit operand conversion | 40 | ready |

### Explicit conversion

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 66 | TS-CAST | CAST | Convert values into declared domains | 40 | ready |
| 67 | TS-CONVERT | CONVERT | Apply explicit conversion styles | 40 | ready |
| 68 | TS-TRY_CAST | TRY_CAST | Separate failed conversions from valid values | 40 | ready |
| 69 | TS-TRY_CONVERT | TRY_CONVERT | Quarantine invalid formatted data | 40 | ready |
| 70 | TS-PARSE | PARSE | Interpret culture-specific text | 24 | ready |
| 71 | TS-TRY_PARSE | TRY_PARSE | Handle culture-specific failures | 20 | ready |
| 72 | TS-ISNUMERIC | ISNUMERIC | Distinguish generic numeric recognition from target validity | 16 | ready |
| 73 | TS-ISDATE | ISDATE | Identify legacy date recognition limits | 16 | ready |

### Decision expressions

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 74 | TS-SIMPLECASE | Simple CASE | Map equality cases to typed labels | 40 | ready |
| 75 | TS-SEARCHED | Searched CASE | Order overlapping branch predicates | 40 | ready |
| 76 | TS-IIF | IIF | Choose one of two compatible return domains | 24 | ready |
| 77 | TS-CHOOSE | CHOOSE | Select from a one-based list | 16 | ready |
| 78 | TS-ISNULL | ISNULL | Replace missing data with type awareness | 40 | ready |
| 79 | TS-COALESCE | COALESCE | Prioritize multiple optional attributes | 40 | ready |
| 80 | TS-NULLIF | NULLIF | Turn a sentinel into a missing value | 40 | ready |
| 81 | TS-GREATEST | GREATEST | Compare scalar alternatives with mixed types | 40 | ready |
| 82 | TS-LEAST | LEAST | Bound values by the smallest available scalar | 40 | ready |

Exit sets · A-21d1ef8ddc2cc9, A-1f86f04e53320a, A-37c009c304b801

## 04 · Text processing


### Character semantics

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 83 | TS-LEN | LEN | Measure logical string length | 40 | ready |
| 84 | TS-DATALENGTH | DATALENGTH | Measure stored byte counts | 40 | ready |
| 85 | TS-ASCII | ASCII | Read a leading encoded byte | 16 | ready |
| 86 | TS-CHAR | CHAR | Construct a character under a code page | 16 | ready |
| 87 | TS-UNICODE | UNICODE | Inspect the first Unicode value | 20 | ready |
| 88 | TS-NCHAR | NCHAR | Construct a Unicode character | 16 | ready |
| 89 | TS-LOWER | LOWER | Normalize case under linguistic rules | 20 | ready |
| 90 | TS-UPPER | UPPER | Produce consistent uppercase labels | 20 | ready |

### Extraction

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 91 | TS-LEFT | LEFT | Take a variable-length prefix | 40 | ready |
| 92 | TS-RIGHT | RIGHT | Retain terminal identifier segments | 40 | ready |
| 93 | TS-SUBSTRING | SUBSTRING | Extract position-based spans | 40 | ready |
| 94 | TS-CHARINDEX | CHARINDEX | Locate a literal delimiter | 40 | ready |
| 95 | TS-PATINDEX | PATINDEX | Locate the first pattern match | 40 | ready |
| 96 | TS-REVERSE | REVERSE | Locate suffix structure by reversing text | 20 | ready |

### Normalization

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 97 | TS-LTRIM | LTRIM | Strip leading characters | 16 | ready |
| 98 | TS-RTRIM | RTRIM | Strip terminal padding | 16 | ready |
| 99 | TS-TRIM | TRIM | Normalize selected boundary characters | 40 | ready |
| 100 | TS-TRIMDIR | Positional TRIM | Select a specific end for cleanup | 16 | ready |
| 101 | TS-REPLACE | REPLACE | Substitute all matching occurrences | 40 | ready |
| 102 | TS-TRANSLATE | TRANSLATE | Apply one-to-one character mapping | 24 | ready |
| 103 | TS-STUFF | STUFF | Splice text at a specified position | 40 | ready |
| 104 | TS-REPLICATE | REPLICATE | Repeat strings for padding | 20 | ready |
| 105 | TS-SPACE | SPACE | Produce fixed-width separators | 12 | ready |

### Text assembly

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 106 | TS-PLUS | String addition | Trace implicit conversions and null propagation | 40 | ready |
| 107 | TS-PIPES | ANSI concatenation operator | Apply double-pipe null semantics | 20 | ready |
| 108 | TS-CONCAT | CONCAT | Assemble typed fragments | 40 | ready |
| 109 | TS-CONCAT_WS | CONCAT_WS | Join optional fields with a separator | 40 | ready |
| 110 | TS-STR | STR | Render fixed-width numeric text | 16 | ready |
| 111 | TS-FORMAT | FORMAT | Render values for a specific culture | 40 | ready |
| 112 | TS-FORMATMESSAGE | FORMATMESSAGE | Substitute typed values into a message | 20 | ready |
| 113 | TS-QUOTENAME | QUOTENAME | Delimit identifiers safely | 24 | ready |
| 114 | TS-STRING_ESCAPE | STRING_ESCAPE | Escape JSON text characters | 20 | ready |

### Similarity and regex

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 115 | TS-SOUNDEX | SOUNDEX | Compare phonetic signatures | 20 | ready |
| 116 | TS-DIFFERENCE | DIFFERENCE | Interpret Soundex similarity scores | 16 | ready |
| 117 | TS-EDIT_DISTANCE | EDIT_DISTANCE | Interpret insertion deletion and substitution costs | 20 | fuzzy |
| 118 | TS-EDIT_DISTANCE_SIMILARITY | EDIT_DISTANCE_SIMILARITY | Normalize edit scores across lengths | 16 | fuzzy |
| 119 | TS-JARO_WINKLER_DISTANCE | JARO_WINKLER_DISTANCE | Assess prefix-sensitive distance | 16 | fuzzy |
| 120 | TS-JARO_WINKLER_SIMILARITY | JARO_WINKLER_SIMILARITY | Calibrate name matching thresholds | 16 | fuzzy |
| 121 | TS-REGEXP_LIKE | REGEXP_LIKE | Validate structured formats using anchored patterns | 40 | ready |
| 122 | TS-REGEXP_COUNT | REGEXP_COUNT | Count regex occurrences | 24 | ready |
| 123 | TS-REGEXP_INSTR | REGEXP_INSTR | Interpret start and end match positions | 24 | ready |
| 124 | TS-REGEXP_SUBSTR | REGEXP_SUBSTR | Extract capture groups | 40 | ready |
| 125 | TS-REGEXP_REPLACE | REGEXP_REPLACE | Rewrite matched groups | 40 | ready |

### Legacy and modern text formats

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 126 | TS-SOUNDCOLL | Linguistic and binary comparison | Separate code-point order from linguistic weights | 24 | ready |
| 127 | TS-MAXTEXT | Large value types | Manage max-length expression propagation | 24 | ready |

Exit sets · A-df2a1b27da0ffb, A-634768413a6b72, A-cb9f6e0f673f0a

## 05 · Numeric computation


### Precision and rounding

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 128 | TS-ABS | ABS | Measure unsigned deviation | 40 | ready |
| 129 | TS-SIGN | SIGN | Classify direction including zero | 16 | ready |
| 130 | TS-ROUND | ROUND | Control scale, ties and truncation | 40 | ready |
| 131 | TS-CEILING | CEILING | Round toward positive infinity | 20 | ready |
| 132 | TS-FLOOR | FLOOR | Round toward negative infinity | 20 | ready |
| 133 | TS-POWER | POWER | Model exponential growth | 40 | ready |
| 134 | TS-SQRT | SQRT | Extract positive square roots | 20 | ready |
| 135 | TS-SQUARE | SQUARE | Measure squared deviations | 16 | ready |
| 136 | TS-EXP | EXP | Invert a natural log transform | 20 | ready |
| 137 | TS-LOG | LOG | Transform positive skewed measures | 24 | ready |
| 138 | TS-LOG10 | LOG10 | Interpret orders of magnitude | 16 | ready |
| 139 | TS-RAND | RAND | Assess seeded pseudorandom behavior | 24 | ready |

### Angles and cyclical measures

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 140 | TS-PI | PI | Define a circular period | 12 | ready |
| 141 | TS-RADIANS | RADIANS | Convert degrees to radians | 16 | ready |
| 142 | TS-DEGREES | DEGREES | Interpret an angle in degrees | 16 | ready |
| 143 | TS-SIN | SIN | Encode a cyclical position | 16 | ready |
| 144 | TS-COS | COS | Construct the complementary cyclical coordinate | 16 | ready |
| 145 | TS-TAN | TAN | Evaluate a slope by angle | 16 | ready |
| 146 | TS-COT | COT | Measure reciprocal slope | 12 | ready |
| 147 | TS-ASIN | ASIN | Recover a principal angle from a ratio | 16 | ready |
| 148 | TS-ACOS | ACOS | Calculate angular distance from normalized similarity | 16 | ready |
| 149 | TS-ATAN | ATAN | Recover an angle from a slope | 16 | ready |
| 150 | TS-ATN2 | ATN2 | Recover direction using two coordinates | 20 | ready |

### Bit manipulation

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 151 | TS-BITAND | Bitwise AND | Test individual flags | 40 | ready |
| 152 | TS-BITOR | Bitwise OR | Combine independent flags | 20 | ready |
| 153 | TS-BITXOR | Bitwise XOR | Toggle selected bits | 20 | ready |
| 154 | TS-BITNOT | Bitwise NOT | Invert a fixed-width pattern | 16 | ready |
| 155 | TS-BIT_COUNT | BIT_COUNT | Count enabled flags | 20 | ready |
| 156 | TS-GET_BIT | GET_BIT | Inspect a single offset | 16 | ready |
| 157 | TS-SET_BIT | SET_BIT | Set or clear a flag | 16 | ready |
| 158 | TS-LEFT_SHIFT | LEFT_SHIFT | Scale a bit pattern left | 16 | ready |
| 159 | TS-RIGHT_SHIFT | RIGHT_SHIFT | Shift a pattern toward lower positions | 16 | ready |

Exit sets · A-3c4c625b522f33, A-a4a84bcae0848e, A-b324a6454014fd

## 06 · Time and calendars


### Temporal domains

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 160 | TS-DATE | Date-only values | Separate calendar dates from instants | 40 | ready |
| 161 | TS-TIME | Time of day | Compare clock values at chosen precision | 40 | ready |
| 162 | TS-LEGACY | DATETIME and SMALLDATETIME | Identify legacy rounding and range loss | 20 | ready |
| 163 | TS-DT2 | DATETIME2 | Choose fractional precision without offset | 40 | ready |
| 164 | TS-DTO | DATETIMEOFFSET | Preserve offsets while comparing instants | 40 | ready |

### Clocks

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 165 | TS-GETDATE | GETDATE | Identify server local time precision | 16 | ready |
| 166 | TS-CURRENT_TIMESTAMP | CURRENT_TIMESTAMP | Recognize the standard legacy timestamp expression | 12 | ready |
| 167 | TS-CURRENT_DATE | CURRENT_DATE | Isolate current server date | 12 | ready |
| 168 | TS-GETUTCDATE | GETUTCDATE | Interpret legacy UTC readings | 16 | ready |
| 169 | TS-SYSDATETIME | SYSDATETIME | Capture finer local timestamps | 16 | ready |
| 170 | TS-SYSUTCDATETIME | SYSUTCDATETIME | Select precise UTC boundaries | 20 | ready |
| 171 | TS-SYSDATETIMEOFFSET | SYSDATETIMEOFFSET | Retain server offset with the instant | 16 | ready |
| 172 | TS-CURRENT_TIMEZONE | CURRENT_TIMEZONE | Identify the server time zone label | 12 | ready |
| 173 | TS-CURRENT_TIMEZONE_ID | CURRENT_TIMEZONE_ID | Distinguish a zone ID from a display label | 12 | ready |

### Construction

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 174 | TS-DATEFROMPARTS | DATEFROMPARTS | Validate year month and day components | 24 | ready |
| 175 | TS-TIMEFROMPARTS | TIMEFROMPARTS | Build clock values with scaled fractions | 20 | ready |
| 176 | TS-DATETIMEFROMPARTS | DATETIMEFROMPARTS | Assemble legacy timestamps | 16 | ready |
| 177 | TS-SMALLDATETIMEFROMPARTS | SMALLDATETIMEFROMPARTS | Build minute-resolution values | 12 | ready |
| 178 | TS-DATETIME2FROMPARTS | DATETIME2FROMPARTS | Compose precise timestamps | 20 | ready |
| 179 | TS-DATETIMEOFFSETFROMPARTS | DATETIMEOFFSETFROMPARTS | Construct an offset-aware timestamp | 20 | ready |

### Calendar math

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 180 | TS-DAY | DAY | Extract calendar day numbers | 16 | ready |
| 181 | TS-MONTH | MONTH | Extract month numbers | 16 | ready |
| 182 | TS-YEAR | YEAR | Resolve the calendar year | 16 | ready |
| 183 | TS-DATEPART | DATEPART | Extract units including week and offset | 40 | ready |
| 184 | TS-DATENAME | DATENAME | Interpret localized calendar names | 40 | ready |
| 185 | TS-DATEADD | DATEADD | Shift calendar boundaries | 40 | ready |
| 186 | TS-BIGDATE | Bigint DATEADD | Assess large interval ranges | 16 | ready |
| 187 | TS-DATEDIFF | DATEDIFF | Count crossed boundaries | 40 | ready |
| 188 | TS-DATEDIFF_BIG | DATEDIFF_BIG | Handle long spans at fine precision | 24 | ready |
| 189 | TS-EOMONTH | EOMONTH | Locate month end under offsets | 40 | ready |
| 190 | TS-DATETRUNC | DATETRUNC | Align instants to period starts | 40 | ready |
| 191 | TS-DATE_BUCKET | DATE_BUCKET | Anchor fixed-width calendar buckets | 40 | ready |
| 192 | TS-ISOWEEK | ISO weeks and week years | Assign cross-year periods consistently | 40 | ready |

### Zone calculations

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 193 | TS-SWITCHOFFSET | SWITCHOFFSET | Re-express the same instant | 24 | ready |
| 194 | TS-TODATETIMEOFFSET | TODATETIMEOFFSET | Attach an offset to a local clock reading | 24 | ready |
| 195 | TS-ZONE | AT TIME ZONE | Apply named zone rules to temporal inputs | 40 | ready |
| 196 | TS-DST | Daylight saving gaps and overlaps | Distinguish skipped and repeated local times | 40 | ready |

Exit sets · A-941866ae965f03, A-e454f457890294, A-9f015ae8f2e44f

## 07 · Grouped analysis


### Grouped shape

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 197 | TS-AGGREGATE | Aggregate grain | Distinguish row and group expressions | 40 | ready |
| 198 | TS-GROUP | GROUP BY | Form distinct grouping keys | 40 | ready |
| 199 | TS-MULTI | Composite grouping | Separate nested business dimensions | 40 | ready |
| 200 | TS-HAVING | HAVING | Apply post-aggregation predicates | 40 | ready |
| 201 | TS-COUNT | COUNT | Distinguish rows and known values | 40 | ready |
| 202 | TS-COUNT_BIG | COUNT_BIG | Budget counters beyond integer range | 20 | volume |
| 203 | TS-COUNTDISTINCT | Distinct aggregation | Measure unique nonmissing inputs | 40 | ready |
| 204 | TS-SUM | SUM | Accumulate measures at a defined grain | 40 | ready |
| 205 | TS-AVG | AVG | Define denominators and return precision | 40 | ready |
| 206 | TS-MIN | MIN | Identify the smallest comparable value | 40 | ready |
| 207 | TS-MAX | MAX | Identify a group maximum | 40 | ready |
| 208 | TS-CONDITIONALAGG | Conditional aggregation | Segment measures without changing base grain | 40 | ready |
| 209 | TS-NULLGROUP | All-NULL groups | Separate empty input from all-missing input | 40 | ready |

### Statistical summaries

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 210 | TS-STDEV | STDEV | Estimate sample dispersion | 40 | ready |
| 211 | TS-STDEVP | STDEVP | Describe population dispersion | 24 | ready |
| 212 | TS-VAR | VAR | Interpret sample variance | 24 | ready |
| 213 | TS-VARP | VARP | Quantify full-population variance | 20 | ready |
| 214 | TS-APPROX_COUNT_DISTINCT | APPROX_COUNT_DISTINCT | Choose acceptable cardinality error | 40 | ready |
| 215 | TS-APPROX_PERCENTILE_CONT | APPROX_PERCENTILE_CONT | Interpret approximate interpolated quantiles | 40 | ready |
| 216 | TS-APPROX_PERCENTILE_DISC | APPROX_PERCENTILE_DISC | Estimate quantiles on the observed domain | 24 | ready |
| 217 | TS-PRODUCT | PRODUCT | Model multiplicative accumulation | 24 | ready |

### Additional aggregate capabilities

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 218 | TS-ANY_VALUE | ANY_VALUE | Recognize arbitrary representative selection within a group | 20 | newbuild |
| 219 | TS-MEDIANFN | MEDIAN aggregate | Distinguish a direct median aggregate from analytic interpolation | 20 | newbuild |
| 220 | TS-QUANTILE | QUANTILE | State a quantile argument and order contract | 20 | newbuild |
| 221 | TS-APPROX_MEDIAN | APPROX_MEDIAN | Assess median approximation error | 16 | newbuild |
| 222 | TS-APPROX_QUANTILE | APPROX_QUANTILE | Evaluate approximate group thresholds | 16 | newbuild |

### Multi-level summaries

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 223 | TS-SETS | GROUPING SETS | Combine independent subtotal levels | 40 | ready |
| 224 | TS-ROLLUP | ROLLUP | Plan hierarchical subtotal paths | 40 | ready |
| 225 | TS-CUBE | CUBE | Account for all dimension combinations | 40 | ready |
| 226 | TS-GROUPING | GROUPING | Separate subtotal nulls from data nulls | 40 | ready |
| 227 | TS-GROUPING_ID | GROUPING_ID | Decode a subtotal bit mask | 40 | ready |
| 228 | TS-STRING_AGG | STRING_AGG | Combine ordered group values | 40 | ready |
| 229 | TS-CHECKSUM_AGG | CHECKSUM_AGG | Screen groups for changes | 20 | ready |

Exit sets · A-d1c0e90c9966be, A-76ba42083d6e9a, A-ec905a961c2807

## 08 · Relationships and sets


### Relational composition

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 230 | TS-JOIN | Join predicates and grain | Predict fanout using key uniqueness | 40 | ready |
| 231 | TS-INNER | INNER JOIN | Retain matching combinations | 40 | ready |
| 232 | TS-LEFTJOIN | LEFT OUTER JOIN | Preserve the left population | 40 | ready |
| 233 | TS-RIGHTJOIN | RIGHT OUTER JOIN | Track the preserved right population | 24 | ready |
| 234 | TS-FULL | FULL OUTER JOIN | Reconcile two populations symmetrically | 40 | ready |
| 235 | TS-CROSS | CROSS JOIN | Budget all combinations | 40 | ready |
| 236 | TS-SELF | Self joins | Resolve two roles of one table | 40 | ready |
| 237 | TS-NONKEY | Range joins | Associate events with validity bands | 40 | ready |
| 238 | TS-COMPOSITE | Composite key joins | Match every key component | 40 | ready |
| 239 | TS-BRIDGE | Many-to-many joins | Traverse a bridge without misweighting | 40 | ready |
| 240 | TS-CHAIN | Multi-table joins | Compose joins at compatible grains | 40 | ready |
| 241 | TS-ONWHERE | ON versus WHERE | Separate matching criteria from survival conditions | 40 | ready |
| 242 | TS-PREAGG | Pre-aggregation before joining | Align measures before combination | 40 | ready |

### Subqueries

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 243 | TS-SCALAR | Scalar subqueries | Enforce a single-value result | 40 | ready |
| 244 | TS-DERIVED | Derived tables | Expose named intermediate columns | 40 | ready |
| 245 | TS-LIST | Membership subqueries | Compare one domain to a relation | 40 | ready |
| 246 | TS-CORR | Correlated subqueries | Track references to an outer row | 40 | ready |
| 247 | TS-EXISTS | EXISTS | Test for a qualifying related row | 40 | ready |
| 248 | TS-ANTI | NOT EXISTS | Identify missing relationships | 40 | ready |
| 249 | TS-ANY | ANY and SOME | Model existential comparisons | 40 | ready |
| 250 | TS-ALL | ALL quantified comparisons | Reason about universal and empty sets | 40 | ready |
| 251 | TS-DIVISION | Relational division | Require coverage of a whole reference set | 40 | ready |
| 252 | TS-CROSSAPPLY | CROSS APPLY | Expand dependent row sources | 40 | ready |
| 253 | TS-OUTERAPPLY | OUTER APPLY | Retain empty dependent results | 40 | ready |

### Row generators

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 254 | TS-VALUES | Table value constructor | Define compatible in-memory rows | 40 | ready |
| 255 | TS-STRING_SPLIT | STRING_SPLIT | Expand tokens including empty segments | 40 | tokens |
| 256 | TS-ORDINAL | Split ordinal positions | Recover token order explicitly | 20 | tokens |
| 257 | TS-GENERATE_SERIES | GENERATE_SERIES | Construct bounded numeric sequences | 40 | ready |
| 258 | TS-REGEXP_MATCHES | REGEXP_MATCHES | Expand capture records | 40 | ready |
| 259 | TS-REGEXP_SPLIT_TO_TABLE | REGEXP_SPLIT_TO_TABLE | Split structured text on complex separators | 40 | tokens |

### Set operators

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 260 | TS-UNIONALL | UNION ALL | Stack compatible result shapes | 40 | ready |
| 261 | TS-UNION | UNION | Deduplicate across projected rows | 40 | ready |
| 262 | TS-INTERSECT | INTERSECT | Find distinct shared tuples | 40 | ready |
| 263 | TS-EXCEPT | EXCEPT | Compute a directional difference | 40 | ready |
| 264 | TS-SETORDER | Set operator precedence | Control mixed set expressions | 24 | ready |

Exit sets · A-49d3a9050eccd1, A-0ef3acb62553d0, A-aadd9b6810bfb6

## 09 · Windows and advanced shapes


### Common table expressions

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 265 | TS-CTE | Nonrecursive CTE | Name a statement-scoped relation | 40 | ready |
| 266 | TS-CTECHAIN | Chained CTEs | Compose staged transformations | 40 | ready |
| 267 | TS-RECURSIVE | Recursive CTE | Define anchor, recursive step and termination | 40 | ready |
| 268 | TS-DEPTH | MAXRECURSION | Distinguish a depth guard from cycle handling | 20 | ready |
| 269 | TS-PATH | Hierarchical path construction | Track roots depth and lineage | 40 | ready |
| 270 | TS-CYCLE | Cycle detection | Detect repeated ancestors per path | 40 | cycle |

### Window definition

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 271 | TS-OVER | OVER | Preserve detail while annotating rows | 40 | ready |
| 272 | TS-PARTITION | PARTITION BY | Define independent analytic populations | 40 | ready |
| 273 | TS-WORDER | Window ordering | Order calculations independently of display | 40 | ready |
| 274 | TS-ROWS | ROWS frames | Bound by physical row offsets | 40 | ready |
| 275 | TS-RANGE | RANGE frames | Include ordering peers consistently | 40 | ready |
| 276 | TS-BOUNDS | Window frame endpoints | Distinguish bounded and unbounded endpoints | 40 | ready |
| 277 | TS-NAMED | Named WINDOW clause | Reuse compatible specifications | 24 | ready |

### Ranking and navigation

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 278 | TS-ROW_NUMBER | ROW_NUMBER | Provide unique positions with stable tie breaks | 40 | ready |
| 279 | TS-RANK | RANK | Retain peer ties and gaps | 40 | ready |
| 280 | TS-DENSE_RANK | DENSE_RANK | Count distinct preceding peer groups | 40 | ready |
| 281 | TS-NTILE | NTILE | Distribute rows into near-equal buckets | 40 | ready |
| 282 | TS-PERCENT_RANK | PERCENT_RANK | Interpret relative rank in a partition | 40 | ready |
| 283 | TS-CUME_DIST | CUME_DIST | Measure cumulative peer proportion | 40 | ready |
| 284 | TS-PERCENTILE_CONT | PERCENTILE_CONT | Interpolate within an ordered distribution | 40 | ready |
| 285 | TS-PERCENTILE_DISC | PERCENTILE_DISC | Select an observed percentile threshold | 40 | ready |
| 286 | TS-LAG | LAG | Access a preceding observation at an offset | 40 | ready |
| 287 | TS-LEAD | LEAD | Inspect future observations within a partition | 40 | ready |
| 288 | TS-FIRST_VALUE | FIRST_VALUE | Select the first value in a frame | 40 | ready |
| 289 | TS-LAST_VALUE | LAST_VALUE | Locate a terminal value within the chosen frame | 40 | ready |
| 290 | TS-IGNORE | IGNORE NULLS and RESPECT NULLS | Distinguish gaps from explicit missing observations | 40 | ready |

### Longitudinal calculations

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 291 | TS-RUNNING | Running balances | Accumulate signed measures in sequence | 40 | ready |
| 292 | TS-ROLLING | Rolling windows | Separate row-count windows from calendar windows | 40 | ready |
| 293 | TS-DELTA | Period-over-period changes | Compute aligned changes over time | 40 | ready |
| 294 | TS-ISLANDS | Gaps and islands | Identify maximal consecutive runs | 40 | ready |
| 295 | TS-SESSIONIZE | Sessionization | Segment activity using inactivity thresholds | 40 | ready |
| 296 | TS-TOPGROUP | Top N per partition | Apply a declared tie policy per entity | 40 | ready |
| 297 | TS-DEDUP | Deterministic deduplication | Define survivors by a stable business key | 40 | ready |
| 298 | TS-ASOF | As-of lookups | Match the latest eligible history row | 40 | ready |
| 299 | TS-CALENDAR | Calendar densification | Fill absent periods at fixed grain | 40 | ready |

### Shape transformations

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 300 | TS-PIVOT | PIVOT | Rotate measures onto a known column domain | 40 | ready |
| 301 | TS-UNPIVOT | UNPIVOT | Normalize wide measures | 40 | shape |
| 302 | TS-TRANSPOSE | Multi-measure reshaping | Preserve paired metrics during reshaping | 40 | shape |

Exit sets · A-3929e4c90b2f9f, A-b9f4200518bf58, A-1b4aa35132f104

## 10 · Data modeling and DDL


### Logical modeling

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 303 | TS-CANDIDATE | Candidate keys | Find minimal identifying attributes | 40 | ready |
| 304 | TS-NATURAL | Natural and surrogate keys | Separate durable identity from changing codes | 40 | ready |
| 305 | TS-FD | Functional dependencies | Infer determinants from business rules | 40 | ready |
| 306 | TS-NF1 | First normal form | Represent repeating attributes as rows | 40 | ready |
| 307 | TS-NF2 | Second normal form | Remove dependencies on part of a compound key | 40 | ready |
| 308 | TS-NF3 | Third normal form | Isolate transitive dependencies | 40 | ready |
| 309 | TS-BCNF | Boyce-Codd normal form | Evaluate every nontrivial determinant | 40 | model |
| 310 | TS-DENORM | Intentional denormalization | Budget read benefits against update anomalies | 40 | ready |

### Structural operations

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 311 | TS-CREATEDB | Database creation and file layout | Plan data and log capacity in a disposable instance | 40 | instance |
| 312 | TS-CREATESCHEMA | Schema creation and ownership | Separate names from permission boundaries | 40 | ddl |
| 313 | TS-CREATETABLE | CREATE TABLE | Specify grain, columns and nullability | 40 | ddl |
| 314 | TS-ALTERTABLE | ALTER TABLE | Stage compatible column changes | 40 | ddl |
| 315 | TS-DROPTABLE | DROP TABLE | Determine dependency-safe removal order | 40 | ddl |
| 316 | TS-RENAME | Object renaming | Trace stale references after renames | 20 | ddl |
| 317 | TS-DEFAULTS | DEFAULT constraints | Supply omitted values consistently | 40 | ddl |
| 318 | TS-REQUIRED | NOT NULL constraints | Enforce required values | 40 | ddl |
| 319 | TS-CHECK | CHECK constraints | Enforce row predicates with unknown semantics | 40 | ddl |
| 320 | TS-PK | PRIMARY KEY | Enforce unique non-null identity | 40 | ddl |
| 321 | TS-UNIQUE | UNIQUE constraints | Constrain alternate keys with SQL Server NULL behavior | 40 | ddl |
| 322 | TS-FK | FOREIGN KEY | Enforce valid references | 40 | ddl |
| 323 | TS-CASCADE | Referential actions | Plan dependent updates and deletes | 40 | ddl |
| 324 | TS-TRUST | Constraint trust and revalidation | Distinguish enabled and trusted checks | 40 | ddl |
| 325 | TS-COMPUTED | Computed columns | Define a derived attribute | 40 | ddl |
| 326 | TS-PERSIST | Persisted computed columns | Evaluate storage and determinism requirements | 40 | ddl |
| 327 | TS-SPARSE | Sparse columns | Evaluate storage for mostly missing attributes | 20 | ddl |
| 328 | TS-COLLATIONDB | Collation design | Resolve schema and temporary comparison conflicts | 40 | ddl |

### Generated values

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 329 | TS-IDENTITY | IDENTITY | Define generated increments and reseed behavior | 40 | ddl |
| 330 | TS-SCOPEID | SCOPE_IDENTITY | Identify the last same-scope identity | 20 | ddl |
| 331 | TS-GLOBALID | @@IDENTITY | Separate session and scope identity | 16 | ddl |
| 332 | TS-IDENT_CURRENT | IDENT_CURRENT | Distinguish object-wide last values | 16 | ddl |
| 333 | TS-IDENT_SEED | IDENT_SEED | Inspect identity origin | 12 | ddl |
| 334 | TS-IDENT_INCR | IDENT_INCR | Inspect identity increments | 12 | ddl |
| 335 | TS-IDENTITYINSERT | IDENTITY_INSERT | Preserve imported identities in a controlled load | 40 | ddl |
| 336 | TS-SEQUENCE | Sequence objects | Plan reusable allocation across tables | 40 | ddl |
| 337 | TS-NEXTVAL | NEXT VALUE FOR | Control allocation order and consumption | 40 | ddl |
| 338 | TS-NEWID | NEWID | Generate unique surrogate identifiers | 20 | ddl |
| 339 | TS-NEWSEQUENTIALID | NEWSEQUENTIALID | Compare local sequential allocation with random keys | 20 | ddl |
| 340 | TS-ROWVERSION | ROWVERSION | Recognize a database change token | 40 | ddl |

Exit sets · A-3ac5d557f6a693, A-1e1612bd23ae00, A-d3818339a81194

## 11 · Mutations and working sets


### Data modification

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 341 | TS-INSERT | INSERT VALUES | Create records with explicit column alignment | 40 | write |
| 342 | TS-INSERTSELECT | INSERT SELECT | Load a set with type and key validation | 40 | ddl |
| 343 | TS-UPDATE | UPDATE | Scope changed attributes and rows | 40 | write |
| 344 | TS-UPDATEJOIN | UPDATE FROM | Choose exactly one source per target | 40 | ddl |
| 345 | TS-DELETE | DELETE | Limit removals while respecting dependencies | 40 | write |
| 346 | TS-TRUNCATE | TRUNCATE TABLE | Evaluate page deallocation and identity effects | 40 | ddl |
| 347 | TS-OUTPUT | OUTPUT | Capture affected keys and before or after images | 40 | write |
| 348 | TS-MERGE | MERGE | Reason about match classification and multi-match failures | 40 | ddl |
| 349 | TS-SELECTINTO | SELECT INTO | Infer and check a new table shape | 40 | ddl |
| 350 | TS-BULK | Bulk import | Specify encodings, delimiters and rejection policy | 40 | file |
| 351 | TS-BCP | Bulk export and bcp | Protect delimiters and null semantics across round trips | 40 | file |

### Temporary storage

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 352 | TS-TEMP | Local temporary tables | Stage intermediate rows with session scope | 40 | ddl |
| 353 | TS-GLOBALTEMP | Global temporary tables | Reason about shared temporary lifetimes | 20 | multi |
| 354 | TS-DECLARE | DECLARE and scalar variables | Define local state and assign types | 40 | ddl |
| 355 | TS-ASSIGN | SET versus SELECT assignment | Handle no-row and multirow assignments | 24 | ddl |
| 356 | TS-TABLEVAR | Table variables | Model batch-scoped intermediate relations | 40 | ddl |
| 357 | TS-TABLETYPE | User-defined table types | Define a reusable structured parameter contract | 40 | ddl |
| 358 | TS-BATCH | GO and batch boundaries | Separate client batches from server statements | 20 | ddl |

### Transaction control

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 359 | TS-TRANSACTION | Explicit transactions | Define an atomic unit and its session lifetime | 40 | write |
| 360 | TS-COMMIT | COMMIT | Distinguish logical completion and durability | 40 | write |
| 361 | TS-ROLLBACK | ROLLBACK | Restore prior state on failure | 40 | write |
| 362 | TS-SAVEPOINT | SAVE TRANSACTION | Recover partially within a valid transaction | 40 | write |
| 363 | TS-NESTED | Nested transaction behavior | Track outer ownership of a transaction | 40 | write |
| 364 | TS-TRANCOUNT | @@TRANCOUNT | Track opening and closing levels | 20 | write |
| 365 | TS-XACT_STATE | XACT_STATE | Distinguish committable, absent and doomed states | 24 | write |
| 366 | TS-IMPLICIT | Implicit transaction mode | Identify statements opening implicit transactions | 24 | write |
| 367 | TS-ABORT | XACT_ABORT | Analyze runtime error handling by session policy | 40 | write |
| 368 | TS-BATCHDML | Batched modifications | Use stable checkpoints and bounded commits | 40 | ddl |

Exit sets · A-67cbfc58499146, A-9f6386aa0b2f60, A-226fca9a9bbcbc

## 12 · Programmability


### Control flow

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 369 | TS-IF | IF and ELSE | Branch on nullable predicates | 40 | ddl |
| 370 | TS-BLOCK | BEGIN and END | Scope multiple statements under a branch | 16 | ddl |
| 371 | TS-WHILE | WHILE | Bound iterative processing and guarantee termination | 40 | ddl |
| 372 | TS-BREAK | BREAK | Exit the nearest active loop | 12 | ddl |
| 373 | TS-CONTINUE | CONTINUE | Skip a loop remainder safely | 12 | ddl |
| 374 | TS-RETURN | RETURN | End a module with an integer status | 20 | ddl |
| 375 | TS-PRINT | PRINT | Report bounded diagnostics | 16 | ddl |
| 376 | TS-WAIT | WAITFOR | Bound delayed execution in a lab | 16 | multi |
| 377 | TS-CURSOR | Cursor lifecycle | Manage row traversal and cleanup | 40 | ddl |
| 378 | TS-FETCHSTATUS | @@FETCH_STATUS | Associate fetch status with the latest cursor operation | 16 | ddl |

### Exceptions

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 379 | TS-TRY | TRY and CATCH | Separate catchable runtime errors from compilation failures | 40 | ddl |
| 380 | TS-THROW | THROW | Preserve original error context or report a new failure | 40 | ddl |
| 381 | TS-RAISERROR | RAISERROR | Interpret legacy severity and formatting behavior | 24 | ddl |
| 382 | TS-ERROR_NUMBER | ERROR_NUMBER | Classify errors by code | 12 | ddl |
| 383 | TS-ERROR_MESSAGE | ERROR_MESSAGE | Capture error details without disclosing secrets | 12 | ddl |
| 384 | TS-ERROR_LINE | ERROR_LINE | Locate a failing statement in the right batch | 12 | ddl |
| 385 | TS-ERROR_STATE | ERROR_STATE | Distinguish contexts sharing an error number | 12 | ddl |
| 386 | TS-ERROR_SEVERITY | ERROR_SEVERITY | Interpret failure severity | 12 | ddl |
| 387 | TS-ERROR_PROCEDURE | ERROR_PROCEDURE | Trace module-level failures | 12 | ddl |
| 388 | TS-ERRORLEGACY | @@ERROR | Read immediate status before another statement | 12 | ddl |
| 389 | TS-SAFETX | Transaction-safe error handling | Respect caller transactions on exceptions | 40 | ddl |

### Reusable objects

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 390 | TS-VIEW | Views | Encapsulate a relational result contract | 40 | ddl |
| 391 | TS-VIEWWRITE | Updatable views and CHECK OPTION | Preserve the view predicate after modifications | 40 | ddl |
| 392 | TS-BINDING | SCHEMABINDING | Protect object dependencies from breaking changes | 40 | ddl |
| 393 | TS-PROC | Stored procedures | Separate parameter contracts and returned result sets | 40 | ddl |
| 394 | TS-PARAMS | Input and default parameters | Distinguish omitted from explicitly null inputs | 40 | ddl |
| 395 | TS-OUTPARAM | Output parameters | Return scalar state to a caller | 40 | ddl |
| 396 | TS-TVP | Table-valued parameters | Pass a strongly typed read-only set | 40 | ddl |
| 397 | TS-NOCOUNT | SET NOCOUNT | Manage protocol row-count messages | 16 | ddl |
| 398 | TS-ROWCOUNT | @@ROWCOUNT | Capture affected rows immediately | 20 | ddl |
| 399 | TS-ROWCOUNT_BIG | ROWCOUNT_BIG | Read wide affected-row counts | 12 | ddl |
| 400 | TS-SCALARFN | Scalar user-defined functions | Express deterministic scalar transformations | 40 | ddl |
| 401 | TS-INLINEFN | Inline table-valued functions | Parameterize a single relational expression | 40 | ddl |
| 402 | TS-MULTIFN | Multi-statement table-valued functions | Stage return rows within a function | 40 | ddl |
| 403 | TS-DMLTRIGGER | DML triggers | Enforce statement-wide rules | 40 | ddl |
| 404 | TS-TRANSITION | inserted and deleted tables | Correlate before and after sets | 40 | ddl |
| 405 | TS-INSTEAD | INSTEAD OF triggers | Route modifications through a view | 40 | ddl |
| 406 | TS-DDLTRIGGER | DDL triggers | Scope change notifications without blocking recovery | 40 | instance |
| 407 | TS-DYNAMIC | Dynamic SQL | Separate query shape from input values | 40 | ddl |
| 408 | TS-EXEC | EXECUTE and batch scope | Resolve names and scope in invoked statements | 40 | ddl |
| 409 | TS-PARAMDYN | sp_executesql | Define strongly typed bound parameters | 40 | ddl |
| 410 | TS-DYNPIVOT | Dynamic pivot contracts | Validate and delimit changing column domains | 40 | ddl |

### Additional module boundaries

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 411 | TS-SYNONYM | Synonyms | Check late-bound object references | 20 | ddl |
| 412 | TS-MODULEUPDATE | CREATE OR ALTER | Preserve object identity and permissions during deployment | 24 | ddl |
| 413 | TS-MODULESET | Persisted module SET options | Distinguish creation-time and execution-time options | 20 | ddl |
| 414 | TS-RECOMPILEPROC | Procedure-level recompilation | Compare persistent and per-call recompile choices | 20 | ddl |
| 415 | TS-OUTPUTINTO | OUTPUT INTO | Persist generated row mappings from a statement | 24 | ddl |

Exit sets · A-bbf9c53f119a82, A-a3738121d1c997, A-705ca4cb591af5

## 13 · Concurrency


### Isolation semantics

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 416 | TS-ACID | ACID properties | Distinguish atomicity, isolation and durability | 40 | multi |
| 417 | TS-DIRTY | Dirty reads | Detect dependence on uncommitted values | 40 | multi |
| 418 | TS-NONREPEAT | Nonrepeatable reads | Track changed values between reads | 40 | multi |
| 419 | TS-PHANTOM | Phantom reads | Track changes to predicate membership | 40 | multi |
| 420 | TS-LOST | Lost updates | Recognize stale read-modify-write cycles | 40 | multi |
| 421 | TS-UNCOMMITTED | READ UNCOMMITTED | Assess inconsistent scans under relaxed isolation | 40 | multi |
| 422 | TS-COMMITTED | READ COMMITTED | Separate committed reads from transaction snapshots | 40 | multi |
| 423 | TS-REPEATABLE | REPEATABLE READ | Protect previously read records | 40 | multi |
| 424 | TS-SERIAL | SERIALIZABLE | Prevent phantom membership changes | 40 | multi |
| 425 | TS-VERSIONING | Row versioning | Measure version lifetime against reader duration | 40 | multi |
| 426 | TS-RCSI | Read committed snapshot | Reason about statement-level snapshots | 40 | isodb |
| 427 | TS-SNAPSHOT | SNAPSHOT isolation | Detect write conflicts and repeatable versions | 40 | isodb |
| 428 | TS-SKEW | Write skew | Recognize invariant violations across disjoint updates | 40 | isodb |
| 429 | TS-OPTIMISTIC | Optimistic concurrency | Detect stale tokens and handle conflicts | 40 | multi |

### Lock diagnostics

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 430 | TS-LOCK | Shared and exclusive locks | Interpret compatible readers and incompatible writers | 40 | multi |
| 431 | TS-UPLOCK | Update locks | Distinguish reservation from exclusive modification | 40 | multi |
| 432 | TS-INTENT | Intent locks | Relate parent resource modes to child locks | 24 | multi |
| 433 | TS-RANGELOCK | Key-range locks | Relate gap protection to access paths | 40 | multi |
| 434 | TS-ESCALATE | Lock escalation | Evaluate granularity changes under pressure | 40 | multi |
| 435 | TS-BLOCKER | Blocking chains | Identify head blockers and wait dependencies | 40 | multi |
| 436 | TS-TIMEOUT | Lock timeouts | Bound waiting and clean up transaction state | 40 | multi |
| 437 | TS-DEADLOCK | Deadlocks | Distinguish cyclic waits from ordinary blocking | 40 | multi |
| 438 | TS-DEADGRAPH | Deadlock graphs | Trace resource ownership and victim selection | 40 | trace |
| 439 | TS-RETRY | Retry and backoff | Define safe idempotent retries after transient failure | 40 | multi |
| 440 | TS-APPLOCK | Application locks | Coordinate a named business critical section | 40 | multi |
| 441 | TS-READPAST | READPAST queue semantics | Assess skipped locked work and starvation | 40 | multi |
| 442 | TS-HOLDLOCK | HOLDLOCK and UPDLOCK protocols | Protect conditional writes within explicit transactions | 40 | multi |
| 443 | TS-NOLOCK | NOLOCK limitations | Recognize duplicate missing and inconsistent reads | 20 | multi |
| 444 | TS-OPTLOCK | Optimized locking | Evaluate transaction ID locking and qualification behavior | 20 | edition |

Exit sets · A-db497bd3c157a4, A-e30e61fd94899b, A-3844a50d249a43

## 14 · Documents and specialized types


### JSON processing

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 445 | TS-ISJSON | ISJSON | Distinguish syntactic validity from a required shape | 40 | ready |
| 446 | TS-JSONPATH | JSON paths | Distinguish lax and strict navigation | 40 | ready |
| 447 | TS-JSON_VALUE | JSON_VALUE | Extract scalar members and preserve types | 40 | ready |
| 448 | TS-JSON_QUERY | JSON_QUERY | Retain structured fragments | 40 | json |
| 449 | TS-JSON_MODIFY | JSON_MODIFY | Model insert update and deletion in document text | 40 | ready |
| 450 | TS-OPENJSON | OPENJSON | Expand objects and arrays into typed rows | 40 | ready |
| 451 | TS-FORJSON | FOR JSON PATH | Control nested output and null omission | 40 | ready |
| 452 | TS-AUTOJSON | FOR JSON AUTO | Predict shape from source hierarchy | 20 | ready |
| 453 | TS-JSON_PATH_EXISTS | JSON_PATH_EXISTS | Distinguish absent paths from present nulls | 40 | ready |
| 454 | TS-JSON_OBJECT | JSON_OBJECT | Construct named object properties | 40 | ready |
| 455 | TS-JSON_ARRAY | JSON_ARRAY | Preserve element order and missing policy | 40 | ready |
| 456 | TS-JSON_OBJECTAGG | JSON_OBJECTAGG | Collect keyed measures at group grain | 40 | ready |
| 457 | TS-JSON_ARRAYAGG | JSON_ARRAYAGG | Collect ordered members per group | 40 | ready |
| 458 | TS-NATIVEJSON | Native JSON type | Compare native document storage to text | 40 | json |
| 459 | TS-JSON_CONTAINS | JSON_CONTAINS | Test typed membership in native JSON | 40 | json |
| 460 | TS-JSONWILD | Array wildcards and WITH ARRAY WRAPPER | Return multiple path matches as arrays | 40 | json |
| 461 | TS-JSONINDEX | JSON indexes | Assess path indexing requirements | 40 | jsonlab |

### XML processing

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 462 | TS-XML | XML data type | Differentiate fragments from single-root documents | 40 | ready |
| 463 | TS-XQUERY | XQuery paths | Select elements attributes and text nodes | 40 | ready |
| 464 | TS-XMLVALUE | XML value method | Extract a typed singleton | 40 | ready |
| 465 | TS-XMLEXIST | XML exist method | Test for a nonempty sequence | 40 | ready |
| 466 | TS-XMLNODES | XML nodes method | Expand repeated elements to context rows | 40 | xml |
| 467 | TS-XMLQUERY | XML query method | Return a structured fragment | 40 | ready |
| 468 | TS-XMLMODIFY | XML modify method | Apply XML DML to a target node | 40 | xmlLab |
| 469 | TS-XMLNS | XML namespaces | Bind names to the correct URI | 40 | xml |
| 470 | TS-TYPEDXML | XML schema collections | Validate typed XML at ingestion | 40 | xmlLab |
| 471 | TS-FORXML | FOR XML PATH | Control hierarchy and escaping | 40 | ready |
| 472 | TS-XMLRAW | FOR XML RAW | Define row-centric serialization | 16 | ready |
| 473 | TS-XMLAUTO | FOR XML AUTO | Infer nesting from table order | 16 | ready |

### Binary and search features

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 474 | TS-COMPRESS | COMPRESS | Estimate compression benefit and CPU cost | 24 | ready |
| 475 | TS-DECOMPRESS | DECOMPRESS | Restore original bytes and declared type | 20 | ready |
| 476 | TS-BASE64_ENCODE | BASE64_ENCODE | Transport bytes in text | 20 | ready |
| 477 | TS-BASE64_DECODE | BASE64_DECODE | Validate padding and recover bytes | 20 | ready |
| 478 | TS-HASH | HASHBYTES | Choose canonical representations for change detection | 40 | ready |
| 479 | TS-CHECKSUM | CHECKSUM | Interpret fast checksums under collation | 20 | ready |
| 480 | TS-BINARY_CHECKSUM | BINARY_CHECKSUM | Compare byte-sensitive change signals | 20 | ready |
| 481 | TS-HIERARCHYID | Hierarchyid | Represent paths and subtree membership | 40 | tree |
| 482 | TS-HIERMOVE | Hierarchyid sibling allocation and reparenting | Preserve path uniqueness during moves | 40 | tree |
| 483 | TS-GEOMETRY | Geometry | Model planar coordinates and distance | 40 | spatial |
| 484 | TS-GEOGRAPHY | Geography | Use geodetic distances and compatible SRIDs | 40 | spatial |
| 485 | TS-SPATIALJOIN | Spatial predicates | Classify containment, intersections and nearest sites | 40 | spatial |
| 486 | TS-FULLTEXT | Full-text catalogs and indexes | Assess language-aware tokenization | 40 | fts |
| 487 | TS-CONTAINS | CONTAINS | Distinguish token prefix and proximity matching | 40 | fts |
| 488 | TS-FREETEXT | FREETEXT | Assess meaning-oriented word matches | 24 | fts |
| 489 | TS-FTTABLE | CONTAINSTABLE | Interpret ranked term matches | 24 | fts |
| 490 | TS-FREETABLE | FREETEXTTABLE | Join ranked semantic word results | 20 | fts |

### Vector search

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 491 | TS-VECTOR | VECTOR data type | Maintain consistent embedding dimension and provenance | 40 | vector |
| 492 | TS-VECTOR_DISTANCE | VECTOR_DISTANCE | Interpret cosine Euclidean and dot measures | 40 | vector |
| 493 | TS-VECTOR_NORM | VECTOR_NORM | Assess vector magnitude | 20 | vector |
| 494 | TS-VECTOR_NORMALIZE | VECTOR_NORMALIZE | Control normalization before comparison | 20 | vector |
| 495 | TS-VECTORPROPERTY | VECTORPROPERTY | Inspect vector dimensions | 12 | vector |
| 496 | TS-VECTORSEARCH | Approximate vector search and vector indexes | Balance recall with search cost | 40 | preview |

### Graph data and traversal

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 497 | TS-NODE | Graph node tables | Model entity identity separately from relational keys | 40 | graph |
| 498 | TS-EDGE | Graph edge tables | Preserve relationship direction and attributes | 40 | graph |
| 499 | TS-MATCHGRAPH | MATCH graph patterns | Read paths across graph relations | 40 | graph |
| 500 | TS-SHORTEST | SHORTEST_PATH | Interpret minimum hop paths | 40 | graph |
| 501 | TS-GRAPHPATH | LAST_NODE | Correlate endpoints of path patterns | 20 | graph |

Exit sets · A-8fc4fb7ed44f56, A-bae4f55e29b466, A-e26e9b730144e1

## 15 · Catalog and runtime introspection


### Metadata resolution

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 502 | TS-CATALOG | System catalog views | Join tables, schemas and columns by internal identifiers | 40 | ready |
| 503 | TS-INFORMATION | INFORMATION_SCHEMA | Understand portable metadata limits | 20 | ready |
| 504 | TS-DB_ID | DB_ID | Resolve database identifiers | 16 | ready |
| 505 | TS-DB_NAME | DB_NAME | Map database IDs to visible names | 16 | ready |
| 506 | TS-ORIGINAL_DB_NAME | ORIGINAL_DB_NAME | Distinguish login and current database | 12 | ready |
| 507 | TS-DATABASEPROPERTYEX | DATABASEPROPERTYEX | Inspect database options and access mode | 20 | ready |
| 508 | TS-SERVERPROPERTY | SERVERPROPERTY | Determine edition and capability gates | 20 | ready |
| 509 | TS-VERSION | @@VERSION | Interpret build strings | 12 | ready |
| 510 | TS-SCHEMA_ID | SCHEMA_ID | Resolve schema-local scope | 16 | ready |
| 511 | TS-SCHEMA_NAME | SCHEMA_NAME | Reconstruct object names from schema IDs | 16 | ready |
| 512 | TS-OBJECT_ID | OBJECT_ID | Verify object name and type | 40 | ready |
| 513 | TS-OBJECT_NAME | OBJECT_NAME | Resolve an object ID in the right database | 16 | ready |
| 514 | TS-OBJECT_SCHEMA_NAME | OBJECT_SCHEMA_NAME | Disambiguate like-named objects | 16 | ready |
| 515 | TS-OBJECT_DEFINITION | OBJECT_DEFINITION | Inspect visible module text | 20 | ready |
| 516 | TS-OBJECTPROPERTY | OBJECTPROPERTY | Inspect object flags | 20 | ready |
| 517 | TS-OBJECTPROPERTYEX | OBJECTPROPERTYEX | Handle variant-valued object attributes | 16 | ready |
| 518 | TS-PARSENAME | PARSENAME | Separate multipart identifiers | 16 | ready |
| 519 | TS-COL_NAME | COL_NAME | Resolve a column by internal ID | 16 | ready |
| 520 | TS-COL_LENGTH | COL_LENGTH | Interpret declared column bytes | 20 | ready |
| 521 | TS-COLUMNPROPERTY | COLUMNPROPERTY | Classify generated and nullable properties | 20 | ready |
| 522 | TS-TYPE_ID | TYPE_ID | Resolve a named data type | 16 | ready |
| 523 | TS-TYPE_NAME | TYPE_NAME | Interpret user and system type metadata | 16 | ready |
| 524 | TS-TYPEPROPERTY | TYPEPROPERTY | Inspect type precision scale and length | 16 | ready |
| 525 | TS-SQL_VARIANT_PROPERTY | SQL_VARIANT_PROPERTY | Inspect the base type of a variant | 16 | type |
| 526 | TS-INDEX_COL | INDEX_COL | Resolve index key positions | 16 | ready |
| 527 | TS-INDEXKEY_PROPERTY | INDEXKEY_PROPERTY | Inspect key sort direction | 16 | ready |
| 528 | TS-INDEXPROPERTY | INDEXPROPERTY | Inspect index attributes | 20 | ready |
| 529 | TS-STATS_DATE | STATS_DATE | Track statistics freshness | 16 | ready |
| 530 | TS-FILE_IDEX | FILE_IDEX | Resolve a logical database file | 12 | ready |
| 531 | TS-FILE_NAME | FILE_NAME | Map a file ID to its logical name | 12 | ready |
| 532 | TS-FILEPROPERTY | FILEPROPERTY | Distinguish allocated pages from used pages | 20 | ready |
| 533 | TS-FILEGROUP_ID | FILEGROUP_ID | Resolve filegroup identity | 12 | ready |
| 534 | TS-FILEGROUP_NAME | FILEGROUP_NAME | Map storage placement to a database | 12 | ready |
| 535 | TS-FILEGROUPPROPERTY | FILEGROUPPROPERTY | Inspect default and read-only filegroups | 16 | ready |
| 536 | TS-ASSEMBLYPROPERTY | ASSEMBLYPROPERTY | Inspect managed assembly metadata | 12 | assembly |
| 537 | TS-STATSPROP | sys.dm_db_stats_properties | Distinguish modification and sampled row counts | 20 | ready |
| 538 | TS-COLUMNSMETA | Result-set metadata discovery | Determine names types and nullability before consumption | 24 | ready |
| 539 | TS-DEPS | Expression dependencies | Trace referenced entities across modules | 40 | ready |
| 540 | TS-GETANSINULL | GETANSINULL | Interpret legacy default column nullability | 12 | ready |
| 541 | TS-FTPROP | FULLTEXTSERVICEPROPERTY | Verify installation independently of edition | 12 | ready |
| 542 | TS-FTCAT | FULLTEXTCATALOGPROPERTY | Interpret catalog state in a full-text lab | 12 | fts |
| 543 | TS-FTLANG | Full-text language resources | Identify language-specific word breakers | 16 | fts |

### Session state

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 544 | TS-SPID | @@SPID | Identify the current session | 12 | ready |
| 545 | TS-APP_NAME | APP_NAME | Interpret application tags | 12 | ready |
| 546 | TS-HOST_NAME | HOST_NAME | Interpret client host claims safely | 12 | ready |
| 547 | TS-HOST_ID | HOST_ID | Distinguish client process and session identifiers | 12 | ready |
| 548 | TS-CONNECTIONPROPERTY | CONNECTIONPROPERTY | Inspect current transport and authentication | 20 | ready |
| 549 | TS-SESSION_ID | SESSION_ID | Check session identity on builds exposing the function | 12 | newbuild |
| 550 | TS-CURRENT_REQUEST_ID | CURRENT_REQUEST_ID | Separate simultaneous request IDs | 12 | ready |
| 551 | TS-CURRENT_TRANSACTION_ID | CURRENT_TRANSACTION_ID | Relate transaction activity to session state | 16 | ready |
| 552 | TS-SESSION_CONTEXT | SESSION_CONTEXT | Scope typed request metadata to a session | 40 | session |
| 553 | TS-CONTEXT_INFO | CONTEXT_INFO | Interpret legacy binary session metadata | 16 | session |
| 554 | TS-SESSIONPROPERTY | SESSIONPROPERTY | Inspect active SET options | 20 | ready |
| 555 | TS-OPTIONS | @@OPTIONS | Decode session option bits | 20 | ready |
| 556 | TS-LANGUAGE | SET LANGUAGE and @@LANGUAGE | Resolve localized session defaults | 20 | session |
| 557 | TS-DATEFIRST | SET DATEFIRST and @@DATEFIRST | Predict first-day effects on weekday numbering | 20 | session |
| 558 | TS-DATEFORMAT | SET DATEFORMAT | Resolve ambiguous input ordering | 20 | session |
| 559 | TS-MINRV | MIN_ACTIVE_ROWVERSION | Choose a safe incremental boundary | 20 | multi |
| 560 | TS-PROCID | @@PROCID | Identify an executing module | 12 | ddl |

### Server counters and configuration

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 561 | TS-SERVERNAME | @@SERVERNAME | Interpret registered local server identity | 12 | ready |
| 562 | TS-SERVICE | @@SERVICENAME | Identify the connected service | 12 | ready |
| 563 | TS-CONNECTIONS | @@CONNECTIONS | Distinguish cumulative attempts from active sessions | 12 | ready |
| 564 | TS-MAXCONN | @@MAX_CONNECTIONS | Inspect the configured connection ceiling | 12 | ready |
| 565 | TS-MAXPREC | @@MAX_PRECISION | Interpret maximum exact numeric precision | 12 | ready |
| 566 | TS-TEXTSIZE | @@TEXTSIZE | Identify session output length limits | 12 | ready |
| 567 | TS-LANGID | @@LANGID | Identify the active session language ID | 12 | ready |
| 568 | TS-LOCKTIME | @@LOCK_TIMEOUT | Interpret default session lock waits | 12 | ready |
| 569 | TS-PACKSIZE | @@PACKET_SIZE | Inspect negotiated network packet size | 12 | ready |
| 570 | TS-IDLE | @@IDLE | Interpret cumulative idle time | 12 | ready |
| 571 | TS-TIMETICKS | @@TIMETICKS | Interpret platform timing units | 12 | ready |
| 572 | TS-CPU | @@CPU_BUSY | Compute bounded CPU activity deltas | 12 | ready |
| 573 | TS-IOBUSY | @@IO_BUSY | Distinguish cumulative I/O activity from query latency | 12 | ready |
| 574 | TS-TOTALREAD | @@TOTAL_READ | Interpret physical disk read counters | 12 | ready |
| 575 | TS-TOTALWRITE | @@TOTAL_WRITE | Separate physical writes from row modifications | 12 | ready |
| 576 | TS-TOTALERRORS | @@TOTAL_ERRORS | Recognize disk error counter scope | 12 | ready |
| 577 | TS-RECEIVED | @@PACK_RECEIVED | Track incoming network counters | 12 | ready |
| 578 | TS-SENT | @@PACK_SENT | Track outgoing network counters | 12 | ready |
| 579 | TS-PACKERR | @@PACKET_ERRORS | Differentiate network and SQL errors | 12 | ready |
| 580 | TS-CURSORROWS | @@CURSOR_ROWS | Interpret asynchronous and dynamic cursor counts | 12 | ddl |
| 581 | TS-CURSORSTATUS | CURSOR_STATUS | Test cursor existence and lifecycle | 16 | ddl |
| 582 | TS-NESTLEVEL | @@NESTLEVEL | Track procedure call depth | 12 | ddl |
| 583 | TS-NESTEDTRIG | TRIGGER_NESTLEVEL | Bound trigger recursion | 16 | ddl |
| 584 | TS-EVENTDATA | EVENTDATA | Read event metadata in a DDL trigger | 20 | instance |
| 585 | TS-UPDATECOL | UPDATE trigger predicate | Distinguish a targeted column from a changed value | 20 | ddl |
| 586 | TS-COLUMNSUPDATED | COLUMNS_UPDATED | Decode multi-column update masks | 20 | ddl |

Exit sets · A-444c2ec004b499, A-e6a6907f748f10, A-85862989edb353

## 16 · Physical design


### Rowstore layouts

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 587 | TS-HEAP | Heaps | Evaluate unordered storage and forwarded rows | 40 | index |
| 588 | TS-BTREE | B+ tree navigation | Relate root branches and leaves to ordered traversal | 40 | index |
| 589 | TS-CLUSTER | Clustered indexes | Choose narrow stable clustering keys | 40 | index |
| 590 | TS-NC | Nonclustered indexes | Trace row locators to heap or clustered storage | 40 | index |
| 591 | TS-UQINDEX | Unique indexes | Enforce uniqueness through physical design | 40 | index |
| 592 | TS-COMPOSITEIDX | Composite indexes | Align key prefixes with predicates | 40 | index |
| 593 | TS-DIRECTION | Index key direction | Match mixed sort requirements | 40 | index |
| 594 | TS-INCLUDE | Included columns | Cover projected payload without widening search keys | 40 | index |
| 595 | TS-COVER | Covering indexes | Balance lookup avoidance and write cost | 40 | index |
| 596 | TS-FILTERED | Filtered indexes | Represent a stable subset with selective predicates | 40 | index |
| 597 | TS-COMPUTEDIDX | Computed column indexes | Assess expression determinism and precision | 40 | index |
| 598 | TS-INDEXEDVIEW | Indexed views | Balance materialization costs and read reuse | 40 | index |
| 599 | TS-FILL | Fill factor and page splits | Plan free space for measured insert patterns | 40 | index |
| 600 | TS-COMPRESSION | Row compression | Estimate compact row storage | 40 | index |
| 601 | TS-PAGECOMPRESS | Page compression | Evaluate prefix and dictionary reuse | 40 | index |

### Columnar and specialized indexes

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 602 | TS-COLUMNSTORE | Columnstore architecture | Relate compression and rowgroups to analytical workloads | 40 | index |
| 603 | TS-CCI | Clustered columnstore | Design an analytic base layout | 40 | index |
| 604 | TS-NCCI | Nonclustered columnstore | Balance hybrid read and maintenance costs | 40 | index |
| 605 | TS-SEGMENTS | Segment elimination | Assess segment ranges against filters | 40 | index |
| 606 | TS-DELTASTORE | Delta stores and tuple mover | Diagnose undersized compressed groups | 40 | index |
| 607 | TS-XMLINDEX | Primary and secondary XML indexes | Relate path access to index choice | 40 | xmlLab |
| 608 | TS-SPATIALINDEX | Spatial indexes | Measure candidate reduction and residual tests | 40 | spatial |
| 609 | TS-MEMORY | Memory-optimized tables | Evaluate durability modes and memory budget | 40 | memory |
| 610 | TS-HASHIDX | Hash indexes | Size buckets for equality access | 40 | memory |

### Partitioning and upkeep

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 611 | TS-FILEGROUP | Filegroups and data files | Plan logical and physical placement | 40 | partition |
| 612 | TS-PF | Partition functions | Assign exact boundary values to ranges | 40 | partition |
| 613 | TS-PS | Partition schemes | Map partitions onto filegroups | 40 | partition |
| 614 | TS-PARTITIONFN | $PARTITION | Inspect partition membership | 20 | partition |
| 615 | TS-ALIGN | Aligned indexes | Coordinate unique keys and partition keys | 40 | partition |
| 616 | TS-SWITCH | Partition switching | Validate metadata-only movement requirements | 40 | partition |
| 617 | TS-SLIDING | Sliding window retention | Plan split switch and merge cycles | 40 | partition |
| 618 | TS-ELIMINATE | Partition elimination | Verify pruning from actual plans | 40 | partition |
| 619 | TS-FRAGMENT | Fragmentation and page density | Distinguish page packing from logical fragmentation | 40 | index |
| 620 | TS-REORG | Index reorganization | Choose incremental maintenance based on evidence | 40 | index |
| 621 | TS-REBUILD | Offline index rebuild | Budget locks log use and storage | 40 | index |
| 622 | TS-ONLINE | Online index creation and rebuild | Assess blocking phases and edition requirements | 40 | edition |
| 623 | TS-RESUMABLE | Resumable index operations | Plan pause resume and cleanup | 24 | edition |

Exit sets · A-d5c3cca13ce466, A-faa1fecdf208df, A-f6125d0963b13f

## 17 · Execution and optimization


### Plan interpretation

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 624 | TS-EST | Estimated execution plans | Interpret optimizer predictions without running a workload | 40 | work |
| 625 | TS-ACTUAL | Actual execution plans | Compare runtime counters across operators | 40 | work |
| 626 | TS-IO | STATISTICS IO | Separate logical and physical read counts | 40 | work |
| 627 | TS-TIMING | STATISTICS TIME | Separate compilation CPU and elapsed time | 40 | work |
| 628 | TS-SCAN | Table and index scans | Evaluate scan cost against returned fraction | 40 | work |
| 629 | TS-SEEK | Index seeks | Separate access predicates from residual filters | 40 | work |
| 630 | TS-LOOKUP | Key and RID lookups | Estimate repeated base-row access | 40 | work |
| 631 | TS-LOOPS | Nested loops | Relate outer cardinality to repeated probes | 40 | work |
| 632 | TS-MERGEJOIN | Merge join algorithm | Evaluate sorted input costs and duplicate handling | 40 | work |
| 633 | TS-HASHJOIN | Hash join algorithm | Analyze build-side size and probe cost | 40 | work |
| 634 | TS-ADAPTIVE | Adaptive joins | Interpret runtime switching thresholds | 40 | edition |
| 635 | TS-SORT | Sort operators | Associate order requirements with materialization cost | 40 | work |
| 636 | TS-STREAMAGG | Stream aggregates | Recognize ordered grouping opportunities | 40 | work |
| 637 | TS-HASHAGG | Hash aggregates | Relate distinct groups to memory needs | 40 | work |
| 638 | TS-SPOOL | Eager and lazy spools | Interpret intermediate reuse and rewinds | 40 | work |
| 639 | TS-GRANT | Memory grants | Compare estimated need and actual use | 40 | work |
| 640 | TS-SPILL | Tempdb spills | Connect workfile pressure to poor estimates | 40 | work |
| 641 | TS-PARALLEL | Parallel exchanges and MAXDOP | Read exchange distribution and worker skew | 40 | work |
| 642 | TS-BATCHMODE | Batch mode versus row mode | Evaluate columnstore batch processing | 40 | work |

### Selectivity and rewrites

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 643 | TS-SARG | SARGability | Preserve usable search arguments | 40 | work |
| 644 | TS-IMPLICITPLAN | Implicit conversion costs | Locate type conversion on access columns | 40 | work |
| 645 | TS-LIKEPLAN | Prefix and substring search plans | Assess useful prefix selectivity | 40 | work |
| 646 | TS-DATEPLAN | Temporal search optimization | Align interval bounds with index order | 40 | work |
| 647 | TS-CE | Cardinality estimation | Compare estimated and actual row flow | 40 | work |
| 648 | TS-STATS | Statistics histograms | Interpret steps and leading key boundaries | 40 | work |
| 649 | TS-DENSITY | Density vectors | Assess multi-column average selectivity | 40 | work |
| 650 | TS-STATSUPDATE | Statistics maintenance | Choose sampling and refresh policies | 40 | index |
| 651 | TS-SKEWPLAN | Skew and correlated predicates | Contrast rare and dominant populations | 40 | work |
| 652 | TS-GOAL | Row goals | Explain first-row versus throughput optimization | 40 | work |
| 653 | TS-REWRITE | Equivalent query rewrites | Prove result equivalence before timing | 40 | work |

### Plan reuse and monitoring

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 654 | TS-CACHE | Plan cache and reuse | Distinguish reusable and one-off shapes | 40 | work |
| 655 | TS-SNIFF | Parameter sniffing | Relate compile inputs to runtime skew | 40 | work |
| 656 | TS-RECOMPILE | Recompilation | Trade compilation time for input-specific plans | 40 | work |
| 657 | TS-HINTS | Query and table hints | Evaluate targeted overrides with exit criteria | 40 | work |
| 658 | TS-PSP | Parameter-sensitive plan optimization | Inspect eligible dispatcher variants | 40 | work |
| 659 | TS-OPPO | Optional parameter plan optimization | Recognize dynamic optional predicates | 40 | work |
| 660 | TS-INLINING | Scalar UDF inlining | Evaluate eligibility and plan transformation | 40 | work |
| 661 | TS-DEFERRED | Table variable deferred compilation | Relate first-execution cardinality to plan reuse | 40 | work |
| 662 | TS-INTERLEAVE | Interleaved execution | Assess cardinality corrections for table functions | 40 | work |
| 663 | TS-FEEDBACK | Memory grant feedback | Analyze grant adaptation across repeated executions | 40 | edition |
| 664 | TS-QS | Query Store capture | Plan capture policy and size limits | 40 | qs |
| 665 | TS-QSRUNTIME | Query Store runtime intervals | Compare weighted observations across windows | 40 | qs |
| 666 | TS-QSFORCE | Plan forcing | Identify regressions and monitor forcing failures | 40 | qs |
| 667 | TS-QSHINTS | Query Store hints | Control plan behavior without changing application text | 40 | qs |
| 668 | TS-AUTOTUNE | Automatic plan correction | Evaluate automatic regression responses | 40 | edition |
| 669 | TS-DMV | Dynamic management views | Distinguish current state from cumulative counters | 40 | trace |
| 670 | TS-WAITS | Wait statistics | Attribute waits using scoped deltas | 40 | trace |
| 671 | TS-MISSING | Missing index recommendations | Consolidate overlapping suggestions | 40 | trace |
| 672 | TS-XE | Extended Events | Scope low-volume diagnostics with retention limits | 40 | trace |
| 673 | TS-BENCHMARK | Repeatable performance experiments | Control input distribution cache state and load | 40 | work |

Exit sets · A-d89c7a0ee09bb1, A-50641898c76d8b, A-96883c27d63e2a

## 18 · Security and governance


### Principals and permissions

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 674 | TS-AUTH | Windows authentication and logins | Separate server authentication from database access | 40 | security |
| 675 | TS-DBUSER | Database users | Map database identities to logins or contained principals | 40 | security |
| 676 | TS-ROLE | Database roles | Assign permissions through minimal memberships | 40 | security |
| 677 | TS-GRANTPERM | GRANT | Scope permissions to the smallest securable | 40 | security |
| 678 | TS-DENY | DENY | Reason about explicit denial and exceptions | 40 | security |
| 679 | TS-REVOKE | REVOKE | Remove direct entries and reevaluate inheritance | 40 | security |
| 680 | TS-CHAINSEC | Ownership chaining | Assess permissions across module boundaries | 40 | security |
| 681 | TS-EXECUTEAS | EXECUTE AS and REVERT | Bound impersonation lifetime | 40 | security |
| 682 | TS-SIGNING | Module signing | Delegate narrowly scoped access | 40 | security |
| 683 | TS-LEASTPRIV | Effective least privilege | Verify useful access and expected denials | 40 | security |

### Identity inspection

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 684 | TS-SYSTEM_USER | SYSTEM_USER | Identify the current security context | 16 | ready |
| 685 | TS-ORIGINAL_LOGIN | ORIGINAL_LOGIN | Resolve the original login after impersonation | 16 | security |
| 686 | TS-CURRENT_USER | CURRENT_USER | Identify the active database principal | 16 | ready |
| 687 | TS-SESSION_USER | SESSION_USER | Interpret session user context | 16 | ready |
| 688 | TS-USER_NAME | USER_NAME | Resolve database principal IDs | 16 | ready |
| 689 | TS-USER_ID | USER_ID | Resolve legacy user identifiers | 12 | ready |
| 690 | TS-DATABASE_PRINCIPAL_ID | DATABASE_PRINCIPAL_ID | Resolve database principals by name | 16 | ready |
| 691 | TS-SUSER_SNAME | SUSER_SNAME | Resolve a security identifier to login context | 16 | ready |
| 692 | TS-SUSER_SID | SUSER_SID | Compare login identity by SID | 16 | ready |
| 693 | TS-SUSER_ID | SUSER_ID | Interpret server principal identifiers | 12 | ready |
| 694 | TS-SUSER_NAME | SUSER_NAME | Look up a server principal by ID | 12 | ready |
| 695 | TS-IS_MEMBER | IS_MEMBER | Check current token membership | 16 | ready |
| 696 | TS-IS_ROLEMEMBER | IS_ROLEMEMBER | Evaluate a database role relationship | 20 | ready |
| 697 | TS-IS_SRVROLEMEMBER | IS_SRVROLEMEMBER | Check server role membership limits | 16 | ready |
| 698 | TS-HAS_PERMS_BY_NAME | HAS_PERMS_BY_NAME | Probe one effective permission | 40 | ready |
| 699 | TS-PERMISSIONS | fn_my_permissions | Inventory effective permissions on a securable | 24 | ready |
| 700 | TS-LOGINPROPERTY | LOGINPROPERTY | Interpret non-sensitive login policy metadata in a fictional snapshot | 16 | policy |
| 701 | TS-LEGACYPERM | PERMISSIONS | Recognize legacy permission bitmaps and modern replacements | 12 | ready |
| 702 | TS-BUILTINPERM | fn_builtin_permissions | Relate permission names to securable classes | 20 | ready |

### Data protection

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 703 | TS-RLS | Row-level security | Model predicate-based tenant separation | 40 | security |
| 704 | TS-MASK | Dynamic data masking | Separate presentation controls from access controls | 40 | security |
| 705 | TS-CLASSIFICATION | Data classification | Attach business sensitivity metadata | 20 | security |
| 706 | TS-AUDIT | Database audit | Define minimal auditable actions and retention | 40 | trace |
| 707 | TS-ENCRYPTCELL | Symmetric column encryption | Plan key hierarchy and session key lifetime | 40 | security |
| 708 | TS-ALWAYS | Always Encrypted | Separate client and engine trust boundaries | 40 | client |
| 709 | TS-TDE | Transparent data encryption | Evaluate at-rest coverage and key recovery | 40 | edition |
| 710 | TS-INJECT | Injection prevention | Separate data binding from identifier allowlists | 40 | security |
| 711 | TS-LEDGER | Ledger tables | Evaluate tamper evidence and external digest custody | 40 | ledger |

Exit sets · A-88b800871b0f21, A-1fbe5e902a1609, A-1207ae36654dbb

## 19 · Reliability and administration


### Storage and recoverability

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 712 | TS-TXLOG | Transaction log structure | Relate log records to crash recovery | 40 | instance |
| 713 | TS-VLF | Virtual log files and growth | Evaluate growth increments and reuse waits | 40 | instance |
| 714 | TS-SIMPLE | Simple recovery model | Plan full-backup exposure and log reuse | 40 | instance |
| 715 | TS-FULLMODEL | Full recovery model | Establish and preserve the log chain | 40 | instance |
| 716 | TS-BULKMODEL | Bulk-logged recovery | Evaluate minimally logged recovery trade-offs | 40 | instance |
| 717 | TS-RPO | Recovery objectives | Translate business loss and outage tolerances into restore plans | 40 | instance |
| 718 | TS-BACKUP | Full backups | Define a restorable consistent base | 40 | instance |
| 719 | TS-DIFF | Differential backups | Track changes since the differential base | 40 | instance |
| 720 | TS-COPYONLY | Copy-only backups | Preserve the differential base during ad hoc copies | 24 | instance |
| 721 | TS-LOGBACKUP | Transaction log backups | Identify required chain continuity | 40 | instance |
| 722 | TS-TAIL | Tail-log backups | Assess final recoverable changes before restore | 40 | instance |
| 723 | TS-VERIFY | Backup checksums and verification | Separate media checks from recovery drills | 40 | instance |
| 724 | TS-RESTORE | Restore with relocation | Map logical files to isolated destinations | 40 | instance |
| 725 | TS-RECOVERY | Restore sequencing | Choose recovering and nonrecovering states | 40 | instance |
| 726 | TS-PIT | Point-in-time recovery | Map a recovery target to the correct log interval | 40 | instance |
| 727 | TS-BACKUPZIP | Backup compression | Balance compression and resource limits | 20 | edition |
| 728 | TS-BACKUPCRYPT | Backup encryption | Preserve recoverable key custody | 40 | edition |
| 729 | TS-CHECKDB | DBCC CHECKDB | Interpret consistency evidence and recovery choices | 40 | instance |
| 730 | TS-RECOVERYTEST | Disaster recovery rehearsals | Verify data permissions and time objectives after recovery | 40 | instance |
| 731 | TS-DBSNAP | Database snapshots | Plan a point-in-time read-only view and growth budget | 40 | instance |
| 732 | TS-FILESTREAM | FILESTREAM storage | Evaluate external binary storage lifecycle | 40 | filestream |
| 733 | TS-FILECTX | GET_FILESTREAM_TRANSACTION_CONTEXT | Interpret transactional streaming context | 16 | filestream |

### Operations

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 734 | TS-TEMPDB | Tempdb capacity and contention | Separate version store, temporary objects and workfiles | 40 | instance |
| 735 | TS-FILESIZE | Capacity planning and autogrowth | Forecast data log and temporary demand | 40 | instance |
| 736 | TS-ADR | Accelerated database recovery | Evaluate persistent version storage and rollback | 40 | edition |
| 737 | TS-MAINTENANCE | Maintenance orchestration | Define dependencies, observability and retry boundaries | 40 | instance |
| 738 | TS-AGENT | SQL Server Agent jobs | Design job steps and failure notifications | 40 | edition |
| 739 | TS-HA | Availability groups and failover | Distinguish high availability from recoverable history | 40 | edition |
| 740 | TS-SHIPPING | Log shipping | Analyze standby lag and restore continuity | 40 | edition |
| 741 | TS-REPLICATION | Replication publishing | Evaluate distributor and subscriber boundaries | 40 | edition |
| 742 | TS-CDC | Change data capture | Interpret txlog-driven before and after images | 40 | edition |
| 743 | TS-TRACKING | Change tracking | Maintain synchronization versions and retention windows | 40 | tracking |
| 744 | TS-BROKER | Service Broker queues | Model reliable asynchronous delivery boundaries | 40 | edition |
| 745 | TS-RESOURCE | Resource Governor | Model workload classification and resource pools | 40 | edition |

Exit sets · A-8d5e530b780520, A-ff9cb6e4657a23, A-626b05266c3bea

## 20 · Data engineering


### Historical state

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 746 | TS-PERIOD | System-versioned temporal tables | Design current and history period columns | 40 | history |
| 747 | TS-SYSTEMTIME | FOR SYSTEM_TIME AS OF | Reconstruct a past database state | 40 | history |
| 748 | TS-TEMPRANGE | Temporal range queries | Distinguish overlapping and contained versions | 40 | history |
| 749 | TS-RETENTION | Temporal history retention | Plan cleanup and validation | 40 | history |
| 750 | TS-SCD1 | Type 1 dimensions | Define overwrite behavior for corrections | 40 | history |
| 751 | TS-SCD2 | Type 2 dimensions | Preserve versions and nonoverlapping intervals | 40 | history |
| 752 | TS-BITEMP | Bitemporal modeling | Distinguish business-effective and system-recorded time | 40 | history |

### Ingestion contracts

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 753 | TS-STAGE | Raw landing and lineage | Retain reproducible source identity and original fields | 40 | pipeline |
| 754 | TS-PROFILE | Data quality profiling | Measure completeness, uniqueness and validity separately | 40 | ready |
| 755 | TS-REJECT | Quarantine and reason codes | Capture multiple validation failures per record | 40 | pipeline |
| 756 | TS-ORPHAN | Orphan reconciliation | Separate unresolved keys from malformed identifiers | 40 | ready |
| 757 | TS-MATCH | Entity resolution | Score plausible matches and ambiguous ties | 40 | pairs |
| 758 | TS-IDEMPOTENT | Idempotent loading | Define replay-safe keys and side effects | 40 | pipeline |
| 759 | TS-WATERMARK | Incremental watermarks | Track stable composite high-water boundaries | 40 | pipeline |
| 760 | TS-LATE | Late-arriving facts | Repair earlier periods without duplicating facts | 40 | pipeline |
| 761 | TS-UPSERT | Concurrent upserts | Preserve uniqueness under racing writers | 40 | multi |
| 762 | TS-RECONCILE | Source-to-target controls | Balance accepted rejected and deferred rows | 40 | pipeline |
| 763 | TS-DRIFT | Schema drift | Version field contracts and reject incompatible changes | 40 | pipeline |
| 764 | TS-CHECKSUMLOAD | Change detection | Detect real updates using canonical values | 40 | pipeline |
| 765 | TS-RESTART | Restartable pipelines | Resume from a durable batch boundary | 40 | pipeline |

### Warehousing

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 766 | TS-STAR | Star schema modeling | Separate dimensions facts and grain | 40 | ready |
| 767 | TS-CONFORM | Conformed dimensions | Define shared keys across business processes | 40 | ready |
| 768 | TS-FACTLESS | Factless facts | Measure occurrence and absence independently | 40 | ready |
| 769 | TS-SNAPSHOTFACT | Periodic snapshots | Distinguish balances from flows | 40 | snap |
| 770 | TS-ACCUMULATE | Accumulating snapshots | Track process milestones and open cases | 40 | ready |
| 771 | TS-BRIDGEWEIGHT | Bridge weighting | Allocate facts across many-to-many categories | 40 | weight |
| 772 | TS-ADDITIVITY | Semi-additive measures | Choose valid aggregation axes | 40 | ready |

### External data contracts

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 773 | TS-OPENROWSET | OPENROWSET BULK | Distinguish local file scope from client paths | 40 | file |
| 774 | TS-FORMATFILE | Bulk format files | Map file fields independently of destination order | 24 | file |
| 775 | TS-CSV | CSV quoting and embedded records | Preserve delimited text with embedded separators | 40 | file |
| 776 | TS-EXTERNAL | External table contracts | Assess external schemas and capability limits | 40 | external |

### Backend contracts

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 777 | TS-KEYSET | Keyset pagination | Define stable continuation tokens | 40 | ready |
| 778 | TS-API | Result-set contracts | Specify stable types names and ordering across versions | 40 | ddl |
| 779 | TS-IDEMAPI | Request idempotency | Separate repeated requests from legitimate repeat orders | 40 | multi |
| 780 | TS-QUEUE | Transactional outbox | Coordinate durable state and event publication | 40 | multi |
| 781 | TS-POOL | Connection pooling state | Guard request boundaries under reused sessions | 40 | client |

### Application data access

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 782 | TS-ODBC | ODBC connection lifetime | Specify transaction ownership and bounded command timeouts | 40 | client |
| 783 | TS-BINDINGCLIENT | Driver parameter binding | Preserve SQL types nullability and lengths across driver calls | 40 | client |
| 784 | TS-STREAM | Streaming result consumption | Bound memory for ordered result processing | 40 | client |
| 785 | TS-BATCHBIND | Array binding and batch sizes | Balance network calls against rollback cost | 40 | client |
| 786 | TS-CANCEL | Command cancellation | Check transaction outcome after a client timeout | 40 | client |
| 787 | TS-CONTRACTS | Multiple result sets | Validate response order and consume deferred errors | 40 | client |

Exit sets · A-b8fd7af391620f, A-a0793c4bf6af23, A-1412ee615bd140

## 21 · Business intelligence


### Commerce and finance

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 788 | TS-BOOKINGS | Gross checkout value | Classify orders before cancellations and returns | 40 | ready |
| 789 | TS-REALIZED | Net captured sales | Separate captures from authorizations and credits | 40 | ready |
| 790 | TS-INVOICE | Invoice reconciliation | Reconcile issued totals to tender and frozen lines | 40 | ready |
| 791 | TS-SPLITPAY | Split tender attribution | Allocate captured amounts by payment method | 40 | ready |
| 792 | TS-DECLINE | Payment decline rate | Define attempt-level success and terminal state | 40 | ready |
| 793 | TS-AOV | Average order value | Choose qualifying orders and denominators | 40 | ready |
| 794 | TS-DISCOUNT | Discount leakage | Test effective discount and coupon attribution | 40 | ready |
| 795 | TS-RETURNRATE | Return incidence and severity | Separate returned units from order-level refunds | 40 | ready |
| 796 | TS-MARGIN | Contribution margin | Separate known costs from missing fulfillment expenses | 40 | cost |
| 797 | TS-FXRATE | Currency translation | Apply rates by market and effective period | 40 | ready |
| 798 | TS-BUDGET | Budget variance | Compare performance at a common planning grain | 40 | budget |
| 799 | TS-SHARE | Mix and share of total | Choose the correct retained population for proportions | 40 | ready |
| 800 | TS-GROWTH | Comparable period growth | Compare aligned completed periods | 40 | ready |
| 801 | TS-PARETO | Pareto contribution | Define cumulative share including boundary peers | 40 | ready |

### Customer and campaign measures

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 802 | TS-FUNNEL | Ordered funnel analysis | Define stage order and attribution windows | 40 | ready |
| 803 | TS-ATTRIBUTION | First and last touch attribution | Assign conversions to eligible prior contacts | 40 | ready |
| 804 | TS-LIFT | Campaign incrementality | Distinguish descriptive response from causal lift | 40 | experiment |
| 805 | TS-ROI | Campaign return on spend | Compare attributed net revenue with actual spend | 40 | spend |
| 806 | TS-ABANDON | Basket abandonment | Separate pending from abandoned carts at cutoff | 40 | expiry |
| 807 | TS-RFM | Recency frequency and monetary segmentation | Score comparable active populations | 40 | ready |
| 808 | TS-LOYALTY | Loyalty liability | Track point balances and redemption assumptions | 40 | points |
| 809 | TS-MRR | Monthly recurring revenue | Align active subscription terms to month boundaries | 40 | ready |
| 810 | TS-CHANGES | Subscription movement bridge | Separate new lost expanded and contracted value | 40 | plans |

### Operations and workforce

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 811 | TS-ONTIME | On-time delivery | Define due populations and late open shipments | 40 | ready |
| 812 | TS-FILLRATE | Unit fill rate | Reconcile explicit splits with implicit complete shipments | 40 | ready |
| 813 | TS-TURNOVER | Inventory turnover | Compare dispatch to average inventory at aligned grain | 40 | snap |
| 814 | TS-STOCKOUT | Stockout duration | Bound time below reorder threshold | 40 | stocktime |
| 815 | TS-SUPPLIER | Supplier reliability | Compare quoted and realized lead times | 40 | ready |
| 816 | TS-SLA | Support SLA compliance | Treat open cases as censored at an evaluation cutoff | 40 | sla |
| 817 | TS-FRAUD | Fraud detection performance | Separate flagged activity from confirmed loss | 40 | labels |
| 818 | TS-HEADCOUNT | Point-in-time headcount | Resolve effective employment intervals | 40 | ready |
| 819 | TS-COMP | Compensation progression | Align raises with employment and reporting periods | 40 | ready |
| 820 | TS-ABSENCE | Attendance and utilization | Distinguish missing shifts from zero minutes | 40 | schedule |

Exit sets · A-f7a6fadf8a68dc, A-f3807451b2cfd9, A-adf4b1449a6592

## 22 · Applied statistics and data science


### Customer lifecycle

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 821 | TS-COHORT | Cohort construction | Anchor membership to a reproducible first event | 40 | ready |
| 822 | TS-RETENTIONCURVE | Retention curves | Align cohort ages and observable periods | 40 | ready |
| 823 | TS-CHURN | Churn and reactivation | Define inactive thresholds and return events | 40 | ready |
| 824 | TS-SURVIVAL | Survival risk sets | Measure event-free exposure and censoring | 40 | ready |
| 825 | TS-LTV | Observed customer lifetime value | Aggregate net value over a fixed observation horizon | 40 | ready |
| 826 | TS-SEGMENTCHANGE | Segment transition matrices | Trace movement between consecutive effective attributes | 40 | ready |
| 827 | TS-BASKET | Market basket affinity | Compute support confidence and lift on distinct baskets | 40 | ready |
| 828 | TS-RECOMMEND | Recommendation candidate ranking | Exclude previous purchases and rank by past affinity | 40 | recommend |

### Time series

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 829 | TS-TREND | Trend decomposition | Separate long-run drift from recurring variation | 40 | ready |
| 830 | TS-SEASON | Seasonal indices | Compare equivalent calendar units across years | 40 | ready |
| 831 | TS-MOVING | Weighted moving averages | Normalize weights over observed windows | 40 | ready |
| 832 | TS-EWMA | Exponentially weighted smoothing | Propagate a stateful estimate in temporal order | 40 | ready |
| 833 | TS-ANOMALY | Time-series anomaly flags | Bound expected variation using past windows | 40 | ready |
| 834 | TS-FORECAST | Forecast backtesting | Use rolling origins and honest horizons | 40 | ready |
| 835 | TS-ACCURACY | Forecast error metrics | Compare absolute squared and relative error | 40 | ready |

### Statistical features

| Order | ID | Topic | Objective | Slots | Gate |
|---:|---|---|---|---:|---|
| 836 | TS-MEDIAN | Median and interquartile range | Interpret robust location and spread | 40 | ready |
| 837 | TS-OUTLIERS | Outlier treatment and winsorization | Preserve flags alongside capped measures | 40 | ready |
| 838 | TS-ZSCORE | Standard scores | Scale within the intended population | 40 | ready |
| 839 | TS-MINMAX | Min-max scaling | Normalize against fixed training ranges | 40 | ready |
| 840 | TS-CORRELATION | Pearson correlation | Use complete observation pairs and inspect degeneracy | 40 | ready |
| 841 | TS-COV | Covariance | Match sample and population denominators | 40 | ready |
| 842 | TS-REGRESSION | Simple linear regression summaries | Compute sufficient statistics and inspect residuals | 40 | ready |
| 843 | TS-SAMPLING | Random sampling | Distinguish page-level sampling from independent rows | 40 | ready |
| 844 | TS-STRATA | Stratified sampling | Preserve small subgroups with explicit weights | 40 | ready |
| 845 | TS-ABTEST | Experimental group balance | Check allocation ratios and baseline balance | 40 | experiment |
| 846 | TS-UNCERTAINTY | Confidence intervals | Represent sampling uncertainty and effective counts | 40 | experiment |
| 847 | TS-IMPUTE | Missing-value imputation | Keep missingness flags and reference populations | 40 | ready |
| 848 | TS-FEATURES | Point-in-time feature construction | Restrict each feature to information available at scoring | 40 | ready |
| 849 | TS-SPLIT | Training and evaluation partitions | Avoid leakage across time and repeated entities | 40 | ready |
| 850 | TS-CONFUSION | Classification confusion matrix | Reconcile predicted and labeled populations | 40 | labels |
| 851 | TS-PRECISION | Precision and recall | Evaluate asymmetric false positive and false negative costs | 40 | labels |
| 852 | TS-THRESHOLD | Threshold trade-offs and ROC analysis | Sweep cutoffs with tie-aware rates | 40 | labels |
| 853 | TS-DRIFTMETRIC | Distribution drift | Compare stable bins across observed periods | 40 | ready |
| 854 | TS-PRIVACY | Small-cell disclosure controls | Assess suppression and differencing risk | 40 | privacy |

Exit sets · A-d59337b195dd2c, A-e98e9ae2351073, A-0384f02ae40008
