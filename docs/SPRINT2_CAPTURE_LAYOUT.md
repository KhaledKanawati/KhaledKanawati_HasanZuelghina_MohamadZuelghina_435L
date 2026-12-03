# Sprint II screenshot layout

The 558-page capture-layout report follows the earlier report format: service route tables, individual full-size capture pages, owner-labelled captions and a linked capture index. There are 486 reserved panels: 387 API cases and 99 other execution captures. All 67 business operations have positive and applicable rejected cases; health and controlled-fault routes bring the deployed route/method count to 103.

These are empty placeholders, not photographs or proof of execution. Replace the frame, fill in the observed result, and keep its caption next to the image. Fresh Sprint II API regression screenshots belong here; the original Sprint I report stays unchanged. An identical duplicate case may be cross-referenced to its actual picture after verifying that it demonstrates the same input, role and outcome.

All 486 capture-index page numbers were checked against the rendered frames. After inserting screenshots or changing text, press Ctrl+A then F9 in Word to refresh the index and contents.

The 24 original Sprint I commits, their authors and dates remain ancestors of sprint2. The Git ancestry record is in docs/sprint2_results/ancestry_audit.json. Add the actual GitHub history pictures to the three reserved Git panels.

| Capture | Page | Service | Type | Operation |
| --- | --- | --- | --- | --- |
| S2-001 | 155 | users | API regression | Login admin |
| S2-002 | 156 | users | API regression | Login analyst |
| S2-003 | 157 | users | API regression | Login employee |
| S2-004 | 158 | users | API regression | Login auditor |
| S2-005 | 159 | users | API regression | Invalid password |
| S2-006 | 216 | assets | API regression | Missing bearer token |
| S2-007 | 160 | users | API regression | Registration success |
| S2-008 | 161 | users | API regression | Duplicate username |
| S2-009 | 162 | users | API regression | Invalid email |
| S2-010 | 163 | users | API regression | Weak password |
| S2-011 | 164 | users | API regression | All users |
| S2-012 | 165 | users | API regression | Existing username |
| S2-013 | 166 | users | API regression | Missing username |
| S2-014 | 167 | users | API regression | User before update |
| S2-015 | 168 | users | API regression | Update user |
| S2-016 | 169 | users | API regression | User after update |
| S2-017 | 170 | users | API regression | Role catalog as auditor |
| S2-018 | 171 | users | API regression | Role catalog denied to employee |
| S2-019 | 172 | users | API regression | Create elevated user |
| S2-020 | 173 | users | API regression | View assigned role |
| S2-021 | 174 | users | API regression | Revoke role denied |
| S2-022 | 175 | users | API regression | Revoke elevated role |
| S2-023 | 176 | users | API regression | Verify Employee fallback |
| S2-024 | 177 | users | API regression | Create user with no activity |
| S2-025 | 217 | assets | API regression | Create Low asset |
| S2-026 | 218 | assets | API regression | Create Medium asset |
| S2-027 | 219 | assets | API regression | Create High asset |
| S2-028 | 220 | assets | API regression | Create Critical asset |
| S2-029 | 221 | assets | API regression | Invalid asset ip_address |
| S2-030 | 222 | assets | API regression | Invalid asset criticality |
| S2-031 | 223 | assets | API regression | All assets |
| S2-032 | 224 | assets | API regression | One asset |
| S2-033 | 225 | assets | API regression | Asset before update |
| S2-034 | 226 | assets | API regression | Missing asset |
| S2-035 | 227 | assets | API regression | Asset search name |
| S2-036 | 228 | assets | API regression | Asset search type |
| S2-037 | 229 | assets | API regression | Asset search ip_address |
| S2-038 | 230 | assets | API regression | Asset search department |
| S2-039 | 231 | assets | API regression | Asset search criticality |
| S2-040 | 232 | assets | API regression | Update asset |
| S2-041 | 233 | assets | API regression | Asset after update |
| S2-042 | 234 | assets | API regression | Asset list denied |
| S2-043 | 235 | assets | API regression | Asset list allowed |
| S2-044 | 256 | incidents | API regression | Report Low incident |
| S2-045 | 257 | incidents | API regression | Report Medium incident |
| S2-046 | 258 | incidents | API regression | Report High incident |
| S2-047 | 259 | incidents | API regression | Report Critical incident |
| S2-048 | 260 | incidents | API regression | Report without known asset |
| S2-049 | 261 | incidents | API regression | All incidents |
| S2-050 | 262 | incidents | API regression | Incident detail |
| S2-051 | 263 | incidents | API regression | Missing incident |
| S2-052 | 264 | incidents | API regression | Assignment denied |
| S2-053 | 265 | incidents | API regression | Assign analyst |
| S2-054 | 266 | incidents | API regression | Assigned incident detail |
| S2-055 | 267 | incidents | API regression | Invalid incident jump |
| S2-056 | 268 | incidents | API regression | Incident to Under Investigation |
| S2-057 | 269 | incidents | API regression | Incident to Mitigated |
| S2-058 | 270 | incidents | API regression | Incident to Resolved |
| S2-059 | 271 | incidents | API regression | Incident to Closed |
| S2-060 | 272 | incidents | API regression | Add investigation note |
| S2-061 | 273 | incidents | API regression | Incident with linked notes |
| S2-062 | 274 | incidents | API regression | Missing title |
| S2-063 | 275 | incidents | API regression | Invalid severity |
| S2-064 | 290 | threats | API regression | Create IP Address threat |
| S2-065 | 291 | threats | API regression | Create Domain threat |
| S2-066 | 292 | threats | API regression | Create File Hash threat |
| S2-067 | 293 | threats | API regression | Duplicate indicator |
| S2-068 | 294 | threats | API regression | Invalid IP Address |
| S2-069 | 295 | threats | API regression | Invalid Domain |
| S2-070 | 296 | threats | API regression | Invalid File Hash |
| S2-071 | 297 | threats | API regression | All threats |
| S2-072 | 298 | threats | API regression | Threat before update |
| S2-073 | 299 | threats | API regression | Missing threat |
| S2-074 | 300 | threats | API regression | Threat search type |
| S2-075 | 301 | threats | API regression | Threat search severity |
| S2-076 | 302 | threats | API regression | Threat search source |
| S2-077 | 303 | threats | API regression | Threat search value |
| S2-078 | 304 | threats | API regression | Update threat |
| S2-079 | 305 | threats | API regression | Threat after update |
| S2-080 | 324 | logs | API regression | Create Information log |
| S2-081 | 325 | logs | API regression | Create Warning log |
| S2-082 | 326 | logs | API regression | All logs |
| S2-083 | 327 | logs | API regression | One log |
| S2-084 | 328 | logs | API regression | Missing log |
| S2-085 | 329 | logs | API regression | Admin logs |
| S2-086 | 330 | logs | API regression | User with no logs |
| S2-087 | 331 | logs | API regression | Log search user_id |
| S2-088 | 332 | logs | API regression | Log search created_at |
| S2-089 | 333 | logs | API regression | Log search action |
| S2-090 | 334 | logs | API regression | Log search severity |
| S2-091 | 335 | logs | API regression | Log search service |
| S2-092 | 383 | vulnerabilities | API regression | Create Low vulnerability |
| S2-093 | 384 | vulnerabilities | API regression | Create Medium vulnerability |
| S2-094 | 385 | vulnerabilities | API regression | Create High vulnerability |
| S2-095 | 386 | vulnerabilities | API regression | Create Critical vulnerability |
| S2-096 | 387 | vulnerabilities | API regression | All vulnerabilities |
| S2-097 | 388 | vulnerabilities | API regression | Vulnerability before update |
| S2-098 | 389 | vulnerabilities | API regression | Missing vulnerability |
| S2-099 | 390 | vulnerabilities | API regression | Invalid vulnerability transition |
| S2-100 | 391 | vulnerabilities | API regression | Vulnerability to Under Investigation |
| S2-101 | 392 | vulnerabilities | API regression | Vulnerability to In Progress |
| S2-102 | 393 | vulnerabilities | API regression | Vulnerability to Resolved |
| S2-103 | 394 | vulnerabilities | API regression | Vulnerability to Closed |
| S2-104 | 395 | vulnerabilities | API regression | Vulnerability after update |
| S2-105 | 396 | vulnerabilities | API regression | Vulnerability search cve |
| S2-106 | 397 | vulnerabilities | API regression | Vulnerability search severity |
| S2-107 | 398 | vulnerabilities | API regression | Vulnerability search asset_id |
| S2-108 | 399 | vulnerabilities | API regression | Vulnerability search status |
| S2-109 | 416 | notifications | API regression | Create notification 1 |
| S2-110 | 417 | notifications | API regression | Create notification 2 |
| S2-111 | 418 | notifications | API regression | User notifications |
| S2-112 | 419 | notifications | API regression | User without notifications |
| S2-113 | 420 | notifications | API regression | Notification unread |
| S2-114 | 421 | notifications | API regression | Missing notification |
| S2-115 | 422 | notifications | API regression | Mark notification read |
| S2-116 | 423 | notifications | API regression | Notification after read |
| S2-117 | 424 | notifications | API regression | Notification search user_id |
| S2-118 | 425 | notifications | API regression | Notification search type |
| S2-119 | 426 | notifications | API regression | Notification search severity |
| S2-120 | 427 | notifications | API regression | Notification search status |
| S2-121 | 446 | playbooks | API regression | Create playbook 1 |
| S2-122 | 447 | playbooks | API regression | Create playbook 2 |
| S2-123 | 448 | playbooks | API regression | All playbooks |
| S2-124 | 449 | playbooks | API regression | Missing playbook |
| S2-125 | 450 | playbooks | API regression | Add step 2 |
| S2-126 | 451 | playbooks | API regression | Add step 1 |
| S2-127 | 452 | playbooks | API regression | Playbook actions ordered by step |
| S2-128 | 453 | playbooks | API regression | Invalid action jump |
| S2-129 | 454 | playbooks | API regression | Action to In Progress |
| S2-130 | 455 | playbooks | API regression | Action to Completed |
| S2-131 | 354 | reports | API regression | Report summary |
| S2-132 | 355 | reports | API regression | Report incidents |
| S2-133 | 356 | reports | API regression | Report assets |
| S2-134 | 357 | reports | API regression | Report threats |
| S2-135 | 358 | reports | API regression | Report vulnerabilities |
| S2-136 | 359 | reports | API regression | Report activity |
| S2-137 | 360 | reports | API regression | Analyst denied reports |
| S2-138 | 178 | users | API regression | Temporary user |
| S2-139 | 179 | users | API regression | Denied user delete |
| S2-140 | 180 | users | API regression | Allowed user delete |
| S2-141 | 236 | assets | API regression | Temporary asset |
| S2-142 | 237 | assets | API regression | Denied asset delete |
| S2-143 | 238 | assets | API regression | Allowed asset delete |
| S2-144 | 306 | threats | API regression | Temporary threat |
| S2-145 | 307 | threats | API regression | Denied threat delete |
| S2-146 | 308 | threats | API regression | Allowed threat delete |
| S2-147 | 336 | logs | API regression | Temporary log |
| S2-148 | 337 | logs | API regression | Denied log delete |
| S2-149 | 338 | logs | API regression | Allowed log delete |
| S2-150 | 400 | vulnerabilities | API regression | Temporary vulnerability |
| S2-151 | 401 | vulnerabilities | API regression | Denied vulnerability delete |
| S2-152 | 402 | vulnerabilities | API regression | Allowed vulnerability delete |
| S2-153 | 428 | notifications | API regression | Temporary notification |
| S2-154 | 429 | notifications | API regression | Denied notification delete |
| S2-155 | 430 | notifications | API regression | Allowed notification delete |
| S2-156 | 456 | playbooks | API regression | Temporary playbook |
| S2-157 | 457 | playbooks | API regression | Denied playbook delete |
| S2-158 | 458 | playbooks | API regression | Allowed playbook delete |
| S2-159 | 339 | logs | API regression | Missing user_id in a manual log |
| S2-160 | 431 | notifications | API regression | Invalid notification severity |
| S2-161 | 459 | playbooks | API regression | Missing playbook name |
| S2-162 | 361 | reports | API regression | Unknown report type |
| S2-163 | 362 | reports | API regression | Unsupported report method |
| S2-164 | 181 | users | API regression | Role catalog as Admin |
| S2-165 | 182 | users | API regression | Role catalog denied to Analyst |
| S2-166 | 183 | users | API regression | Manual account before profile update |
| S2-167 | 184 | users | API regression | Update the manual account profile |
| S2-168 | 185 | users | API regression | Manual account after profile update |
| S2-169 | 186 | users | API regression | Assign the Analyst role |
| S2-170 | 187 | users | API regression | Retrieve the assigned Analyst role |
| S2-171 | 188 | users | API regression | Set the account Inactive |
| S2-172 | 189 | users | API regression | Reject login for an Inactive account |
| S2-173 | 190 | users | API regression | Set the account Suspended |
| S2-174 | 191 | users | API regression | Reject login for a Suspended account |
| S2-175 | 192 | users | API regression | Restore the account to Active |
| S2-176 | 193 | users | API regression | Delete the manual account as Admin |
| S2-177 | 239 | assets | API regression | Create the history demonstration asset |
| S2-178 | 240 | assets | API regression | Update asset location and criticality |
| S2-179 | 241 | assets | API regression | Retrieve asset audit history |
| S2-180 | 340 | logs | API regression | Reject an unsupported log severity |
| S2-181 | 363 | reports | API regression | Manual session summary report |
| S2-182 | 364 | reports | API regression | Manual session incidents report |
| S2-183 | 365 | reports | API regression | Manual session assets report |
| S2-184 | 366 | reports | API regression | Manual session threats report |
| S2-185 | 367 | reports | API regression | Manual session vulnerabilities report |
| S2-186 | 368 | reports | API regression | Manual session activity report |
| S2-187 | 194 | users | API regression | Create privileged user as Analyst |
| S2-188 | 195 | users | API regression | List users as Analyst |
| S2-189 | 196 | users | API regression | Update profile with invalid email |
| S2-190 | 197 | users | API regression | Change role as Auditor |
| S2-191 | 198 | users | API regression | View assigned roles as Analyst |
| S2-192 | 199 | users | API regression | Set unsupported account status |
| S2-193 | 242 | assets | API regression | Search assets as Employee |
| S2-194 | 243 | assets | API regression | View asset history as Employee |
| S2-195 | 244 | assets | API regression | Update asset with invalid criticality |
| S2-196 | 276 | incidents | API regression | List incidents without authentication |
| S2-197 | 277 | incidents | API regression | Add investigation note as Auditor |
| S2-198 | 309 | threats | API regression | List threats as Employee |
| S2-199 | 310 | threats | API regression | Search threats as Employee |
| S2-200 | 311 | threats | API regression | Update threat with invalid severity |
| S2-201 | 341 | logs | API regression | List audit logs as Employee |
| S2-202 | 342 | logs | API regression | Search audit logs as Employee |
| S2-203 | 343 | logs | API regression | View user audit logs as Employee |
| S2-204 | 369 | reports | API regression | Generate incident report as Analyst |
| S2-205 | 370 | reports | API regression | Generate asset report as Analyst |
| S2-206 | 371 | reports | API regression | Generate threat report as Analyst |
| S2-207 | 372 | reports | API regression | Generate vulnerability report as Analyst |
| S2-208 | 373 | reports | API regression | Generate activity report as Analyst |
| S2-209 | 403 | vulnerabilities | API regression | Create vulnerability with CVSS above ten |
| S2-210 | 404 | vulnerabilities | API regression | List vulnerabilities as Employee |
| S2-211 | 405 | vulnerabilities | API regression | Search vulnerabilities as Employee |
| S2-212 | 432 | notifications | API regression | Read another user notification list as Employee |
| S2-213 | 433 | notifications | API regression | Search notifications as Employee |
| S2-214 | 434 | notifications | API regression | Mark notification read as Auditor |
| S2-215 | 460 | playbooks | API regression | List playbooks as Employee |
| S2-216 | 461 | playbooks | API regression | Add action with zero step number |
| S2-217 | 200 | users | HTTP status | Login admin |
| S2-218 | 201 | users | HTTP status | Login analyst |
| S2-219 | 202 | users | HTTP status | Login employee |
| S2-220 | 203 | users | HTTP status | Login auditor |
| S2-221 | 204 | users | HTTP status | Healthy readiness |
| S2-222 | 205 | users | HTTP status | Successful read |
| S2-223 | 206 | users | HTTP status | 400 - missing fields |
| S2-224 | 207 | users | HTTP status | 401 - no token |
| S2-225 | 208 | users | HTTP status | 403 - forbidden |
| S2-226 | 209 | users | HTTP status | 404 - missing resource |
| S2-227 | 210 | users | HTTP status | 500 - controlled exception |
| S2-228 | 211 | users | HTTP status | 503 - controlled outage |
| S2-229 | 245 | assets | HTTP status | Healthy readiness |
| S2-230 | 246 | assets | HTTP status | Successful read |
| S2-231 | 247 | assets | HTTP status | 400 - missing fields |
| S2-232 | 248 | assets | HTTP status | 401 - no token |
| S2-233 | 249 | assets | HTTP status | 403 - forbidden |
| S2-234 | 250 | assets | HTTP status | 404 - missing resource |
| S2-235 | 251 | assets | HTTP status | 500 - controlled exception |
| S2-236 | 252 | assets | HTTP status | 503 - controlled outage |
| S2-237 | 278 | incidents | HTTP status | Healthy readiness |
| S2-238 | 279 | incidents | HTTP status | Successful read |
| S2-239 | 280 | incidents | HTTP status | 400 - missing fields |
| S2-240 | 281 | incidents | HTTP status | 401 - no token |
| S2-241 | 282 | incidents | HTTP status | 403 - forbidden |
| S2-242 | 283 | incidents | HTTP status | 404 - missing resource |
| S2-243 | 284 | incidents | HTTP status | 500 - controlled exception |
| S2-244 | 285 | incidents | HTTP status | 503 - controlled outage |
| S2-245 | 312 | threats | HTTP status | Healthy readiness |
| S2-246 | 313 | threats | HTTP status | Successful read |
| S2-247 | 314 | threats | HTTP status | 400 - missing fields |
| S2-248 | 315 | threats | HTTP status | 401 - no token |
| S2-249 | 316 | threats | HTTP status | 403 - forbidden |
| S2-250 | 317 | threats | HTTP status | 404 - missing resource |
| S2-251 | 318 | threats | HTTP status | 500 - controlled exception |
| S2-252 | 319 | threats | HTTP status | 503 - controlled outage |
| S2-253 | 344 | logs | HTTP status | Healthy readiness |
| S2-254 | 345 | logs | HTTP status | Successful read |
| S2-255 | 346 | logs | HTTP status | 400 - missing fields |
| S2-256 | 347 | logs | HTTP status | 401 - no token |
| S2-257 | 348 | logs | HTTP status | 403 - forbidden |
| S2-258 | 349 | logs | HTTP status | 404 - missing resource |
| S2-259 | 350 | logs | HTTP status | 500 - controlled exception |
| S2-260 | 351 | logs | HTTP status | 503 - controlled outage |
| S2-261 | 374 | reports | HTTP status | Healthy readiness |
| S2-262 | 375 | reports | HTTP status | Successful read |
| S2-263 | 376 | reports | HTTP status | 400 - invalid input |
| S2-264 | 377 | reports | HTTP status | 401 - no token |
| S2-265 | 378 | reports | HTTP status | 403 - forbidden |
| S2-266 | 379 | reports | HTTP status | 404 - missing resource |
| S2-267 | 380 | reports | HTTP status | 500 - controlled exception |
| S2-268 | 381 | reports | HTTP status | 503 - controlled outage |
| S2-269 | 406 | vulnerabilities | HTTP status | Healthy readiness |
| S2-270 | 407 | vulnerabilities | HTTP status | Successful read |
| S2-271 | 408 | vulnerabilities | HTTP status | 400 - missing fields |
| S2-272 | 409 | vulnerabilities | HTTP status | 401 - no token |
| S2-273 | 410 | vulnerabilities | HTTP status | 403 - forbidden |
| S2-274 | 411 | vulnerabilities | HTTP status | 404 - missing resource |
| S2-275 | 412 | vulnerabilities | HTTP status | 500 - controlled exception |
| S2-276 | 413 | vulnerabilities | HTTP status | 503 - controlled outage |
| S2-277 | 435 | notifications | HTTP status | Healthy readiness |
| S2-278 | 436 | notifications | HTTP status | Successful read |
| S2-279 | 437 | notifications | HTTP status | 400 - missing fields |
| S2-280 | 438 | notifications | HTTP status | 401 - no token |
| S2-281 | 439 | notifications | HTTP status | 403 - forbidden |
| S2-282 | 440 | notifications | HTTP status | 404 - missing resource |
| S2-283 | 441 | notifications | HTTP status | 500 - controlled exception |
| S2-284 | 442 | notifications | HTTP status | 503 - controlled outage |
| S2-285 | 462 | playbooks | HTTP status | Healthy readiness |
| S2-286 | 463 | playbooks | HTTP status | Successful read |
| S2-287 | 464 | playbooks | HTTP status | 400 - missing fields |
| S2-288 | 465 | playbooks | HTTP status | 401 - no token |
| S2-289 | 466 | playbooks | HTTP status | 403 - forbidden |
| S2-290 | 467 | playbooks | HTTP status | 404 - missing resource |
| S2-291 | 468 | playbooks | HTTP status | 500 - controlled exception |
| S2-292 | 469 | playbooks | HTTP status | 503 - controlled outage |
| S2-293 | 320 | threats | HTTP status | Threat cache MISS or HIT |
| S2-294 | 321 | threats | HTTP status | Threat cache repeated HIT |
| S2-295 | 414 | vulnerabilities | HTTP status | Saved vulnerabilities for current analyst |
| S2-296 | 286 | incidents | HTTP status | Incident original version |
| S2-297 | 287 | incidents | HTTP status | Incident version 2 |
| S2-298 | 498 | assets | Enhancement API | Create demo asset |
| S2-299 | 477 | threats | Enhancement API | Create uncached threat |
| S2-300 | 478 | threats | Enhancement API | Cache miss |
| S2-301 | 479 | threats | Enhancement API | Cache hit |
| S2-302 | 480 | threats | Enhancement API | Update invalidates cache |
| S2-303 | 481 | threats | Enhancement API | Fresh read after update |
| S2-304 | 482 | threats | Enhancement API | Delete invalidates cache |
| S2-305 | 483 | threats | Enhancement API | Read after deletion |
| S2-306 | 486 | vulnerabilities | Enhancement API | Create saved vulnerability |
| S2-307 | 487 | vulnerabilities | Enhancement API | Analyst saves item |
| S2-308 | 488 | vulnerabilities | Enhancement API | Analyst sees own saved item |
| S2-309 | 489 | vulnerabilities | Enhancement API | Admin saved items are separate |
| S2-310 | 490 | vulnerabilities | Enhancement API | Employee may not save |
| S2-311 | 491 | vulnerabilities | Enhancement API | Analyst removes saved item |
| S2-312 | 527 | incidents | Enhancement API | Create incident for recommendation |
| S2-313 | 528 | incidents | Enhancement API | Assign analyst |
| S2-314 | 534 | playbooks | Enhancement API | Create Low playbook |
| S2-315 | 535 | playbooks | Enhancement API | Create High playbook |
| S2-316 | 536 | playbooks | Enhancement API | Ranked recommendations |
| S2-317 | 537 | playbooks | Enhancement API | Recommendations deny employee |
| S2-318 | 529 | incidents | Enhancement API | Original incidents |
| S2-319 | 530 | incidents | Enhancement API | Version 2 envelope |
| S2-320 | 512 | reports | Enhancement API | Healthy dependency call |
| S2-321 | 513 | reports | Enhancement API | Closed circuit |
| S2-322 | 514 | reports | Enhancement API | Readiness detects dependency outage |
| S2-323 | 515 | reports | Enhancement API | Liveness remains healthy |
| S2-324 | 516 | reports | Enhancement API | Dependency failure |
| S2-325 | 517 | reports | Enhancement API | Dependency failure |
| S2-326 | 518 | reports | Enhancement API | Dependency failure |
| S2-327 | 519 | reports | Enhancement API | Open circuit |
| S2-328 | 520 | reports | Enhancement API | Open circuit fails fast |
| S2-329 | 521 | reports | Enhancement API | Half-open probe allowed |
| S2-330 | 522 | reports | Enhancement API | Dependency recovery |
| S2-331 | 523 | reports | Enhancement API | Circuit closed after recovery |
| S2-332 | 499 | assets | Enhancement API | Asset persists after restart |
| S2-333 | 500 | assets | Enhancement API | Old token rejected after rotation |
| S2-334 | 472 | users | Enhancement API | Login admin |
| S2-335 | 501 | assets | Enhancement API | New token works after rotation |
| S2-336 | 50 | users | Operational API | Basic service health |
| S2-337 | 51 | users | Operational API | Live service process |
| S2-338 | 52 | users | Operational API | Unavailable readiness |
| S2-339 | 57 | assets | Operational API | Basic service health |
| S2-340 | 58 | assets | Operational API | Live service process |
| S2-341 | 59 | assets | Operational API | Unavailable readiness |
| S2-342 | 64 | incidents | Operational API | Basic service health |
| S2-343 | 65 | incidents | Operational API | Live service process |
| S2-344 | 66 | incidents | Operational API | Unavailable readiness |
| S2-345 | 71 | threats | Operational API | Basic service health |
| S2-346 | 72 | threats | Operational API | Live service process |
| S2-347 | 73 | threats | Operational API | Unavailable readiness |
| S2-348 | 78 | logs | Operational API | Basic service health |
| S2-349 | 79 | logs | Operational API | Live service process |
| S2-350 | 80 | logs | Operational API | Unavailable readiness |
| S2-351 | 85 | reports | Operational API | Basic service health |
| S2-352 | 86 | reports | Operational API | Live service process |
| S2-353 | 87 | reports | Operational API | Unavailable readiness |
| S2-354 | 92 | vulnerabilities | Operational API | Basic service health |
| S2-355 | 93 | vulnerabilities | Operational API | Live service process |
| S2-356 | 94 | vulnerabilities | Operational API | Unavailable readiness |
| S2-357 | 507 | notifications | Operational API | Basic service health |
| S2-358 | 508 | notifications | Operational API | Live service process |
| S2-359 | 509 | notifications | Operational API | Unavailable readiness |
| S2-360 | 103 | playbooks | Operational API | Basic service health |
| S2-361 | 104 | playbooks | Operational API | Live service process |
| S2-362 | 105 | playbooks | Operational API | Unavailable readiness |
| S2-363 | 212 | users | API regression | Missing authentication - user_role |
| S2-364 | 213 | users | API regression | Missing authentication - view_user_roles |
| S2-365 | 214 | users | API regression | Missing authentication - user_status |
| S2-366 | 253 | assets | API regression | Missing authentication - asset_history |
| S2-367 | 254 | assets | API regression | Missing authentication - update_asset |
| S2-368 | 288 | incidents | API regression | Missing authentication - add_note |
| S2-369 | 322 | threats | API regression | Missing authentication - update_threat |
| S2-370 | 352 | logs | API regression | Missing authentication - user_logs |
| S2-371 | 524 | reports | Enhancement API | Missing authentication - dependency_states |
| S2-372 | 443 | notifications | API regression | Missing authentication - user_notifications |
| S2-373 | 444 | notifications | API regression | Missing authentication - read_notification |
| S2-374 | 470 | playbooks | API regression | Missing authentication - create_action |
| S2-375 | 492 | vulnerabilities | Enhancement API | Missing authentication - saved_vulnerabilities |
| S2-376 | 493 | vulnerabilities | Enhancement API | Missing authentication - unsave_vulnerability |
| S2-377 | 531 | incidents | Enhancement API | Missing authentication - incidents_v2 |
| S2-378 | 473 | users | Enhancement API | Quota exhausted |
| S2-379 | 474 | users | Enhancement API | Quota window recovered |
| S2-380 | 475 | users | Enhancement API | Changed quota configuration |
| S2-381 | 494 | vulnerabilities | Enhancement API | Repeated save stays unique |
| S2-382 | 495 | vulnerabilities | Enhancement API | Saved list empty after removal |
| S2-383 | 496 | vulnerabilities | Enhancement API | Missing saved target |
| S2-384 | 538 | playbooks | Enhancement API | No matching category |
| S2-385 | 539 | playbooks | Enhancement API | Unassigned analyst denied |
| S2-386 | 540 | playbooks | Enhancement API | Missing recommendation incident |
| S2-387 | 532 | incidents | Enhancement API | V2 retains Employee scope |
| S2-388 | 5 | users | Build | PyBuilder build, tests and package |
| S2-389 | 6 | users | Build | Make targets and generated package contents |
| S2-390 | 32 | users | Tests | Automated success, error and boundary tests |
| S2-391 | 53 | users | Docker | Image build and generated configuration |
| S2-392 | 54 | users | Docker | Running container, logs, ports and network |
| S2-393 | 55 | users | Docker | Stop, start and retained data |
| S2-394 | 110 | users | Profiling | CPU before and after |
| S2-395 | 111 | users | Profiling | Line profile before and after |
| S2-396 | 112 | users | Profiling | Memory workload and comparison |
| S2-397 | 113 | users | Profiling | Coverage and measured optimization results |
| S2-398 | 8 | assets | Build | PyBuilder build, tests and package |
| S2-399 | 9 | assets | Build | Make targets and generated package contents |
| S2-400 | 34 | assets | Tests | Automated success, error and boundary tests |
| S2-401 | 60 | assets | Docker | Image build and generated configuration |
| S2-402 | 61 | assets | Docker | Running container, logs, ports and network |
| S2-403 | 62 | assets | Docker | Stop, start and retained data |
| S2-404 | 115 | assets | Profiling | CPU before and after |
| S2-405 | 116 | assets | Profiling | Line profile before and after |
| S2-406 | 117 | assets | Profiling | Memory workload and comparison |
| S2-407 | 118 | assets | Profiling | Coverage and measured optimization results |
| S2-408 | 11 | incidents | Build | PyBuilder build, tests and package |
| S2-409 | 12 | incidents | Build | Make targets and generated package contents |
| S2-410 | 36 | incidents | Tests | Automated success, error and boundary tests |
| S2-411 | 67 | incidents | Docker | Image build and generated configuration |
| S2-412 | 68 | incidents | Docker | Running container, logs, ports and network |
| S2-413 | 69 | incidents | Docker | Stop, start and retained data |
| S2-414 | 120 | incidents | Profiling | CPU before and after |
| S2-415 | 121 | incidents | Profiling | Line profile before and after |
| S2-416 | 122 | incidents | Profiling | Memory workload and comparison |
| S2-417 | 123 | incidents | Profiling | Coverage and measured optimization results |
| S2-418 | 14 | threats | Build | PyBuilder build, tests and package |
| S2-419 | 15 | threats | Build | Make targets and generated package contents |
| S2-420 | 38 | threats | Tests | Automated success, error and boundary tests |
| S2-421 | 74 | threats | Docker | Image build and generated configuration |
| S2-422 | 75 | threats | Docker | Running container, logs, ports and network |
| S2-423 | 76 | threats | Docker | Stop, start and retained data |
| S2-424 | 125 | threats | Profiling | CPU before and after |
| S2-425 | 126 | threats | Profiling | Line profile before and after |
| S2-426 | 127 | threats | Profiling | Memory workload and comparison |
| S2-427 | 128 | threats | Profiling | Coverage and measured optimization results |
| S2-428 | 17 | logs | Build | PyBuilder build, tests and package |
| S2-429 | 18 | logs | Build | Make targets and generated package contents |
| S2-430 | 40 | logs | Tests | Automated success, error and boundary tests |
| S2-431 | 81 | logs | Docker | Image build and generated configuration |
| S2-432 | 82 | logs | Docker | Running container, logs, ports and network |
| S2-433 | 83 | logs | Docker | Stop, start and retained data |
| S2-434 | 130 | logs | Profiling | CPU before and after |
| S2-435 | 131 | logs | Profiling | Line profile before and after |
| S2-436 | 132 | logs | Profiling | Memory workload and comparison |
| S2-437 | 133 | logs | Profiling | Coverage and measured optimization results |
| S2-438 | 20 | reports | Build | PyBuilder build, tests and package |
| S2-439 | 21 | reports | Build | Make targets and generated package contents |
| S2-440 | 42 | reports | Tests | Automated success, error and boundary tests |
| S2-441 | 88 | reports | Docker | Image build and generated configuration |
| S2-442 | 89 | reports | Docker | Running container, logs, ports and network |
| S2-443 | 90 | reports | Docker | Stop, start and retained data |
| S2-444 | 135 | reports | Profiling | CPU before and after |
| S2-445 | 136 | reports | Profiling | Line profile before and after |
| S2-446 | 137 | reports | Profiling | Memory workload and comparison |
| S2-447 | 138 | reports | Profiling | Coverage and measured optimization results |
| S2-448 | 23 | vulnerabilities | Build | PyBuilder build, tests and package |
| S2-449 | 24 | vulnerabilities | Build | Make targets and generated package contents |
| S2-450 | 44 | vulnerabilities | Tests | Automated success, error and boundary tests |
| S2-451 | 95 | vulnerabilities | Docker | Image build and generated configuration |
| S2-452 | 96 | vulnerabilities | Docker | Running container, logs, ports and network |
| S2-453 | 97 | vulnerabilities | Docker | Stop, start and retained data |
| S2-454 | 140 | vulnerabilities | Profiling | CPU before and after |
| S2-455 | 141 | vulnerabilities | Profiling | Line profile before and after |
| S2-456 | 142 | vulnerabilities | Profiling | Memory workload and comparison |
| S2-457 | 143 | vulnerabilities | Profiling | Coverage and measured optimization results |
| S2-458 | 26 | notifications | Build | PyBuilder build, tests and package |
| S2-459 | 27 | notifications | Build | Make targets and generated package contents |
| S2-460 | 46 | notifications | Tests | Automated success, error and boundary tests |
| S2-461 | 99 | notifications | Docker | Image build and generated configuration |
| S2-462 | 100 | notifications | Docker | Running container, logs, ports and network |
| S2-463 | 101 | notifications | Docker | Stop, start and retained data |
| S2-464 | 145 | notifications | Profiling | CPU before and after |
| S2-465 | 146 | notifications | Profiling | Line profile before and after |
| S2-466 | 147 | notifications | Profiling | Memory workload and comparison |
| S2-467 | 148 | notifications | Profiling | Coverage and measured optimization results |
| S2-468 | 29 | playbooks | Build | PyBuilder build, tests and package |
| S2-469 | 30 | playbooks | Build | Make targets and generated package contents |
| S2-470 | 48 | playbooks | Tests | Automated success, error and boundary tests |
| S2-471 | 106 | playbooks | Docker | Image build and generated configuration |
| S2-472 | 107 | playbooks | Docker | Running container, logs, ports and network |
| S2-473 | 108 | playbooks | Docker | Stop, start and retained data |
| S2-474 | 150 | playbooks | Profiling | CPU before and after |
| S2-475 | 151 | playbooks | Profiling | Line profile before and after |
| S2-476 | 152 | playbooks | Profiling | Memory workload and comparison |
| S2-477 | 153 | playbooks | Profiling | Coverage and measured optimization results |
| S2-478 | 502 | assets | Enhancement execution | Missing production secret rejected |
| S2-479 | 503 | assets | Enhancement execution | Safe configuration and key replacement |
| S2-480 | 505 | logs | Enhancement execution | Index plans and timings |
| S2-481 | 484 | threats | Enhancement execution | Cache hit/miss response-time comparison |
| S2-482 | 510 | notifications | Enhancement execution | Controlled failed-database readiness test |
| S2-483 | 525 | reports | Enhancement execution | Failed half-open and parallel probe test |
| S2-484 | 542 | shared | Git | Sprint I GitHub history |
| S2-485 | 543 | shared | Git | Sprint II GitHub history |
| S2-486 | 544 | shared | Git | Git ancestry and ownership |
