# Dashboards: progress of the batches

Written by `tools/dashboard_run.py`; the brief of the agents is [dashboard_agent_brief.md](dashboard_agent_brief.md), the list with one hint per model
[dashboard_backlog.md](dashboard_backlog.md). Three Sonnet agents at a time, one batch each; the main session only gives out the batches, looks at the
pictures, sends corrections back and commits. State: `waiting`, `running`, `done`. **To resume**: `python3 tools/dashboard_run.py status`.

| Batch | State | Subject | Models | Date |
|---|---|---|---|---|
| B01 | done | Buildings and greenhouses; Boilers, nozzles, pipes | 0168 0175 0184 0239 0335 0006 0080 | 2026-12-27 |
| B02 | done | Boilers, nozzles, pipes | 0219 0263 0265 0118 0180 0190 0310 | 2026-12-27 |
| B03 | done | Boilers, nozzles, pipes | 0325 0386 0401 0075 0120 0122 0158 | 2026-12-27 |
| B04 | done | Boilers, nozzles, pipes; Energy systems | 0170 0196 0311 0345 0394 0142 | 2026-12-27 |
| B05 | running | Energy systems; Engines | 0146 0154 0233 0261 0323 0192 | 2026-12-27 |
| B06 | running | Engines | 0034 0149 0152 0221 0223 0272 | 2026-12-27 |
| B07 | running | Engines | 0151 0188 0244 0273 0274 0278 0279 0403 | 2026-12-27 |
| B08 | running | Engines; Combustion | 0178 0185 0206 0275 0276 0277 0331 0046 | 2026-12-27 |
| B09 | waiting | Combustion; Pistons and properties | 0139 0150 0264 0366 0376 0047 0285 0393 |  |
| B10 | waiting | Pistons and properties | 0044 0225 0237 0238 0241 0365 0399 0418 |  |
| B11 | waiting | Pistons and properties; Second law | 0429 0446 0355 0045 0056 0057 0186 0193 |  |
| B12 | waiting | Second law | 0197 0350 0359 0400 0405 0410 0449 |  |
| B13 | waiting | Steady flow; Tanks | 0010 0169 0242 0247 0270 0455 0351 |  |
| B14 | waiting | Tanks | 0048 0172 0230 0243 0283 0320 0356 0408 |  |
| B15 | waiting | Tanks; Heat exchangers | 0442 0447 0448 0452 0456 0027 0173 0026 |  |
| B16 | waiting | Heat exchangers | 0126 0128 0137 0384 0114 0124 0161 |  |
| B17 | waiting | Heat exchangers; Heat transfer | 0127 0346 0357 0370 0404 0412 0424 |  |
| B18 | waiting | Heat transfer | 0438 0439 0440 0445 0457 0423 0407 0421 |  |
| B19 | waiting | Heat transfer; HVAC | 0425 0459 0018 0422 0434 0070 0162 0164 |  |
| B20 | waiting | HVAC | 0017 0073 0163 0030 0215 0232 0287 0290 |  |
| B21 | waiting | HVAC; Compressors, expanders, fans, pumps | 0227 0286 0303 0055 0064 0066 0194 0136 |  |
| B22 | waiting | Compressors, expanders, fans, pumps | 0157 0245 0269 0117 0189 0199 0207 0234 |  |
| B23 | waiting | Compressors, expanders, fans, pumps | 0071 0165 0187 0072 0183 0203 0240 0021 |  |
| B24 | waiting | Compressors, expanders, fans, pumps | 0167 0217 0268 0383 0020 0156 0202 |  |
| B25 | waiting | Compressors, expanders, fans, pumps; Turbines and turbomachines | 0260 0174 0182 0224 0282 0314 0023 |  |
| B26 | waiting | Turbines and turbomachines; Power cycles | 0035 0069 0181 0213 0177 0235 0141 |  |
| B27 | waiting | Power cycles | 0204 0294 0296 0200 0218 0220 |  |
| B28 | waiting | Power cycles | 0293 0051 0226 0153 0159 |  |
| B29 | waiting | Power cycles | 0312 0134 0229 0248 |  |
| B30 | waiting | Power cycles | 0252 0191 0208 0004 0053 |  |
| B31 | waiting | Power cycles; Absorption | 0140 0195 0236 0038 0249 0347 |  |
| B32 | waiting | Absorption | 0354 0360 0361 0362 0363 0364 |  |
| B33 | waiting | Absorption | 0372 0374 0388 0390 0419 |  |
| B34 | waiting | Absorption; Heat pumps and refrigeration | 0431 0432 0433 0460 0013 0171 0228 |  |
| B35 | waiting | Heat pumps and refrigeration | 0246 0344 0033 0054 0068 0078 |  |
| B36 | waiting | Heat pumps and refrigeration | 0324 0039 0251 0254 |  |
| B37 | waiting | Heat pumps and refrigeration | 0463 0464 0001 0015 0148 |  |
| B38 | waiting | Heat pumps and refrigeration | 0209 0216 0222 0382 0420 0077 |  |
| B39 | waiting | Heat pumps and refrigeration; Solar | 0212 0319 0129 |  |
| B40 | waiting | Combustion; Pistons and properties; Heat exchangers (function libraries) | 0005 0079 0121 0132 0317 0090 0102 0105 |  |
| B41 | waiting | Heat exchangers; Heat transfer (function libraries) | 0110 0112 0315 0332 0096 0111 0106 0107 |  |
| B42 | waiting | Heat transfer (function libraries) | 0109 0094 0095 0099 0101 0108 0321 0086 |  |
| B43 | waiting | Heat transfer (function libraries) | 0087 0091 0104 0322 0330 0092 0093 0100 |  |
| B44 | waiting | Heat transfer (function libraries) | 0103 0130 0316 0088 0089 0097 0098 0131 |  |
| B45 | waiting | Compressors, expanders, fans, pumps; Turbines and turbomachines; Solar (function libraries) | 0123 0084 0318 0327 0328 0083 |  |
