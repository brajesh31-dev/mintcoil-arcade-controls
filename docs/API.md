# Component APIs

The reference below records distinct native component contracts. Use the exact custom-element tag, wait for module registration before assigning properties, and inspect native FormData with a unique name. Getter/setter shapes are component-specific, and event emission is defined by the source, not a universal promise. Programmatic assignments need not emit user input events. Optional soundEnabled should remain false in tests and examples. See [integration](INTEGRATION.md), [privacy](PRIVACY.md) and [accessibility](ACCESSIBILITY.md).

## Exact source contract catalogue
- `mintcoil-shell-switch`: boolean value getter/setter, native switch button, form value "true" or "false", input and change events on user toggles, optional soundEnabled. visualState reports independent springs for verification.

- `mintcoil-gantry-picker`: value selected toy name or null; pending selection index; grab() and cancel().
- `mintcoil-coil-launcher`: value {power,lastLaunch}; launch event detail {power}; launch().

- `mintcoil-intake-capsule`: value actual file name,size,type,tier array; max 3, max 5 MiB each.
- `mintcoil-rail-progress`: value numeric 0–100 setter/getter, visualState normalized stages.
- `mintcoil-prize-dial-rating`: value numeric 0–5, native radio group and clear.

- `mintcoil-token-stepper`: value integer 0–8 getter/setter.
- `mintcoil-carousel-tabs`: value Toys, Parts or Records; semantic tablist and panel.
- `mintcoil-detent-volume`: value 0–100 step 10; native alternate range; no autoplay.

- `mintcoil-band-range`: value [lower,upper] 0–100 step 5, form value lower,upper.
- `mintcoil-basket-check`: value boolean, form on only when checked.
- `mintcoil-stamp-field`: value string up to twelve code units; clear and native input.

- `mintcoil-key-hold`: value boolean; explicit confirm and relock, form locked/unlocked.
- `mintcoil-winding-timer`: value duration in seconds, remaining and running getters.
- `mintcoil-ticket-search`: value query, records string array, matches getter.

- `mintcoil-prize-carousel`: value Rocket or Cat, native choices.
- `mintcoil-balance-allocation`: value array [left,right] totals eight; setter uses left; form left,right.
- `mintcoil-ticket-discard`: value local short string, review, discard and undo.

- `mintcoil-token-dock`: value ordered array of Bolt, Flower and empty; form CSV.
- `mintcoil-proof-press`: value boolean, form approved or unapproved.
- `mintcoil-gear-sort`: value name/stock/stock-desc, records {name,stock} array, sorted getter.

- `mintcoil-ticket-pagination`: value integer page 1–total, total 1–99.
- `mintcoil-capsule-filter`: value array Star/Moon, records and matches arrays.
- `mintcoil-notice-flag`: value unread/read/dismissed, message string up to 80 chars.

- `mintcoil-inspection-loupe`: value number 1–3 step .25, form numeric zoom.
- `mintcoil-capsule-hue`: value hue in degrees 0–360 step 5, color CSS HSL getter and form value.
- `mintcoil-ribbon-bookmark`: value boolean, form saved/unsaved.

- `mintcoil-safe-password`: value string max64, revealed boolean; form caller value, demo masked.
- `mintcoil-marble-route`: value array two destinations Left/Center/Right or empty, form CSV.
- `mintcoil-clock-time`: value HH:MM 00:00–23:59, form actual time.

- `mintcoil-date-flip`: value YYYY-MM-DD 1900–2100.
- `mintcoil-spotlight-contrast`: value 0–100 step 5; contrast actual calculated ratio.
- `mintcoil-receipt-export`: records {item,quantity} array, payload JSON, value export count.

- `mintcoil-mode-disc`: value Browse/Edit/Review.
- `mintcoil-access-cabinet`: value array Read/Edit/Share, form CSV local flags.
- `mintcoil-weight-converter`: value canonical grams 0–1000; unit g/oz, converted getter.

- `mintcoil-disclosure-pod`: value boolean open/closed, message upto240 characters.
- `mintcoil-tag-punch`: value string array up to6, JSON form value.
- `mintcoil-rewind-history`: value current string, history array, index getter.

- `mintcoil-address-label`: value email string, valid and stamped getters, stamp event.
- `mintcoil-compass-heading`: value 0–359 normalized, direction cardinal getter.
- `mintcoil-shutter-reveal`: value 0–100 step5, message string.

- `mintcoil-tempo-pendulum`: value BPM 40–180 step5, running and beats getters.
- `mintcoil-ticket-format`: value string, valid/checked getters, local formatcheck event.
- `mintcoil-card-archive`: value array archived names, records two names, active getter, JSON form value.

- `mintcoil-film-scrubber`: value seconds, duration 1–120, running getter.
- `mintcoil-week-rack`: value ordered array Mon–Sun, form CSV.
- `mintcoil-priority-tower`: value Urgent/Normal/Low.

- `mintcoil-die-shape`: value committed shape, draft getter.
- `mintcoil-refresh-crank`: value success count; loader callback({signal}); state getter.
- `mintcoil-drawer-save`: value local string, saved getter, storageKey setter.

- `mintcoil-digit-flip`: value four digit string, local only not authentication.
- `mintcoil-tape-length`: value centimeters step5, inches getter.
- `mintcoil-joystick-vector`: value [x,y] each -100–100 step10, form CSV.

- `mintcoil-photo-rotate`: value 0/90/180/270, PNG export locally.
- `mintcoil-parcel-message`: value current draft; log getter, form current draft.
- `mintcoil-threshold-gate`: value 0–100 step5, records {name,score} array up to3, matches getter.

- `mintcoil-lane-transfer`: value selected array, items setter, JSON form value.
- `mintcoil-seal-dialog`: value boolean, form sealed/unsealed.
- `mintcoil-service-lift`: value Inspect/Prepare/Finish, unlocked getter.

- `mintcoil-viewer-split`: value left panel percentage, right 100-value.
- `mintcoil-stock-rack`: value array four slots Star/Moon/empty, counts getter.
- `mintcoil-note-roll`: value string max120, form actual text.

- `mintcoil-manifest-scanner`: value array of unique id/quantity records; state ready/reading/valid/invalid.
- `mintcoil-text-budget`: value text, limit 10–80, over boolean.
- `mintcoil-copy-stamp`: value text; state ready/pending/copied/denied; copyresult event.

- `mintcoil-ratio-counter`: value two integers 1–99; reduced getter.
- `mintcoil-date-span`: value pair ISO dates, days getter or null, reversed getter.
- `mintcoil-pair-tray`: value array of source/destination objects, one-to-one uniqueness.

- `mintcoil-replace-punch`: value literal text, matches getter.
- `mintcoil-mean-gauge`: value array 0–100, mean getter or null.
- `mintcoil-round-robin`: value ordered assignment array, next recipient getter.

- `mintcoil-case-shutter`: value transformed text, source getter, mode getter.
- `mintcoil-match-dock`: value two text strings, mode getter, matched getter; FormData includes texts and mode.
- `mintcoil-expiry-capsule`: value stored note until expiry, remaining seconds getter.

- `mintcoil-blend-chamber`: value second-color percentage, color getter, FormData exact hex.
- `mintcoil-format-register`: value numeric input, formatted and mode getters, FormData actual formatted string.
- `mintcoil-chord-panel`: value shortcut string, armed boolean; no global listener.

- `mintcoil-quorum-rack`: value boolean array, count, required and passed getters.
- `mintcoil-bucket-valve`: value 0–100, bounds and bucket getters.
- `mintcoil-diff-clip`: value text pair, diff getter of op/text.

- `mintcoil-coin-counter`: value counts array; total getter; form counts and total.
- `mintcoil-offset-clock`: value UTC date/time and fixed offset; converted ISO local time getter.
- `mintcoil-column-rack`: value permutation; table follows exact ordering.

- `mintcoil-set-hopper`: value two token arrays, result getter; FormData exact result.
- `mintcoil-weighted-beam`: value sample and weight arrays, mean getter (null at zero weight).
- `mintcoil-duration-gears`: value total seconds, parts getter.

- `mintcoil-easing-rail`: value easing CSS string, duration ms, end boolean.
- `mintcoil-exposure-projector`: value brightness percentage 50–150.
- `mintcoil-snap-board`: value coordinate pair, snap getter; form position and snap.

- `mintcoil-mixture-meter`: value two milliliter counts, percentage getter, actual percentage in FormData.
- `mintcoil-workday-rack`: value start/end pair, days or null, includeWeekends getter.
- `mintcoil-crop-viewer`: value ratio string, dimensions getter.

- `mintcoil-corner-forge`: value radius percent; FormData exact CSS percent.
- `mintcoil-type-press`: value lineHeight and fontSize object.
- `mintcoil-gradient-lens`: value angle degrees; css getter and FormData exact gradient string.

- `mintcoil-shadow-stage`: value X,Y,blur array; css getter and FormData exact drop-shadow.
- `mintcoil-align-platform`: value vertical/horizontal index pair; css getter.
- `mintcoil-direction-printer`: value text/direction object; form actual text/direction.

- `mintcoil-pixel-loupe`: value coordinate pair, color and ready getters; FormData sampled hex.
- `mintcoil-path-measure`: value two coordinate pairs, distance getter; FormData points and distance.
- `mintcoil-json-press`: value source string; result getter, pretty state; FormData real formatted JSON.

- `mintcoil-url-ticket`: value three strings; issued getter; FormData issued URL.
- `mintcoil-markdown-plate`: value source string; proof getter; FormData source.
- `mintcoil-branch-check`: value boolean triple; state getter; FormData boolean triple.

- `mintcoil-silhouette-valve`: value integer threshold; ready getter; FormData threshold.
- `mintcoil-frame-reel`: value frame integer, fps, timecode; FormData exact timecode JSON.
- `mintcoil-csv-docket`: value raw source, rows and reviewed getters; FormData approved rows.

- `mintcoil-decimal-lathe`: value decimal string, places getter and setter, result getter; FormData rounded decimal.
- `mintcoil-record-sieve`: value search string, matches and selected IDs getters; FormData selected IDs.
- `mintcoil-date-shift`: value signed day shift, base date, result getter; FormData shifted date.

- `mintcoil-text-slice`: value source string, range getter and setter, result getter; FormData exact selected string.
- `mintcoil-change-balance`: value baseline and current pair, result and delta getters; FormData percentage.
- `mintcoil-score-cutoff`: value threshold integer, matches getter; FormData exact threshold and passing values.

- `mintcoil-find-index`: value query, matches and index getters; FormData query, current offset and count.
- `mintcoil-key-assignment`: value alias triple; FormData action-to-alias mapping.
- `mintcoil-queue-gate`: value completed prefix and pending getter; FormData completed tasks.

- `mintcoil-label-proof`: value text, width and mode getters/setters; FormData exact configuration.
- `mintcoil-grid-span`: value column/row span; FormData exact spans.
- `mintcoil-border-press`: value width, borderStyle getter/setter; FormData width, style and CSS.

- `mintcoil-optical-fit`: value CSS object-fit mode; FormData mode.
- `mintcoil-logarithmic-dial`: value number, exponent getter; FormData actual number.
- `mintcoil-preset-slots`: value adjustable integer, slots and selected getters; FormData actual configuration.

- `mintcoil-document-carousel`: value document array, page getter/setter; FormData documents and page.
- `mintcoil-debounce-clock`: value committed text; draft, pending and delay; FormData committed text.
- `mintcoil-tally-difference`: value two counters, difference getter; FormData counts and difference.

- `mintcoil-route-breadcrumb`: value path array; children getter; FormData path.
- `mintcoil-command-shelf`: value selected command, query and matches getters; mintcoil-command event; FormData command.
- `mintcoil-notification-channels`: value boolean array; FormData preference mapping.

- `mintcoil-scroll-shuttle`: value scroll percentage; FormData percentage.
- `mintcoil-popover-dock`: value option, open getter; FormData option.
- `mintcoil-inline-edit-press`: value committed label, draft and editing getters; FormData committed label.

- `mintcoil-view-dock`: value view mode; FormData view mode.
- `mintcoil-tracking-rail`: value integer spacing, text getter; FormData spacing and text.
- `mintcoil-aspect-coupler`: value dimension pair, linked and ratio getters; FormData width height linked.

- `mintcoil-time-window`: value time pair, minutes and overnight getters; FormData exact interval.
- `mintcoil-density-fan`: value density mode, padding getter; FormData density mode.
- `mintcoil-pivot-turntable`: value angle, pivot getter/setter; FormData CSS angle and origin.

- `mintcoil-accordion-bay`: value index -1 through 2; FormData selected label.
- `mintcoil-closable-tab-rail`: value selected tab, tabs getter; FormData tabs and selection.
- `mintcoil-validation-station`: value field strings, errors and reviewed getters; FormData only approved fields.

- `mintcoil-sticky-header`: value boolean sticky preference; FormData boolean string.
- `mintcoil-flex-axis`: value flex-direction; FormData direction.
- `mintcoil-serial-mask`: value raw inventory digits, grouped/result getters; FormData raw digits.

- `mintcoil-image-position`: value coordinate pair; FormData x and y percentages.
- `mintcoil-date-format`: value date, locale and result getters; FormData date locale formatted.
- `mintcoil-opacity-blend`: value opacity integer; FormData percentage.

- `mintcoil-snap-track`: value slide index, FormData actual selected card.
- `mintcoil-reading-measure`: value measure integer; FormData measure.
- `mintcoil-text-align-press`: value text alignment; FormData alignment.

- `mintcoil-autocomplete-chute`: value selected option, matches and open getters; FormData selection.
- `mintcoil-tree-branches`: value selected branch, expanded getter/setter; FormData tree state.
- `mintcoil-tag-rename`: value tag array, selected/draft/acceptable getters; FormData tags.

- `mintcoil-page-size-gate`: value page size, page, pages and visible getters; FormData exact page records.
- `mintcoil-range-docket`: value date range, active and matches getters; FormData range and matching IDs.
- `mintcoil-row-detail`: value expanded record IDs; FormData IDs.

- `mintcoil-gap-gauge`: value gap integer; FormData gap.
- `mintcoil-layer-order`: value layer order array; FormData layer order.
- `mintcoil-blur-chamber`: value radius in pixels; FormData radius.

- `mintcoil-focus-ring`: value width 1–8; FormData width.
- `mintcoil-underline-switch`: value boolean; mintcoil-link custom event.
- `mintcoil-wrap-selector`: value normal/anywhere/break-all; FormData wrapping mode.

- `mintcoil-breakpoint-carriage`: value 0–2; FormData compact/medium/wide.
- `mintcoil-conditional-latch`: value {enabled,label}; JSON form value.
- `mintcoil-clamp-rail`: value {min,max,value}; JSON form value.

- `mintcoil-recipient-tray`: value array; capacity 1–4; JSON form value.
- `mintcoil-subject-press`: value {mode,subject,output}; string form value.
- `mintcoil-snooze-bell`: duration 5/15/30; start(), cancel(); value {duration,state,remaining}; reminder event.

- `mintcoil-file-format-gate`: group image/document/data; value {group,file,accepted}; actual File or null form value.
- `mintcoil-line-clamp`: value 1–5; numeric form string.
- `mintcoil-currency-wheel`: value {amount,currency,formatted}; JSON form value.

- `mintcoil-query-dock`: value {key,value,enabled,query}; query string form value.
- `mintcoil-buffer-rail`: value {played,buffered}; JSON form value.
- `mintcoil-normalize-press`: value {source,mode,result}; result string form value.

- `mintcoil-tri-filter`: value all/include/exclude; filtered records; string form value.
- `mintcoil-tooltip-anchor`: value top/right/bottom/left; open state; string form value.
- `mintcoil-resize-jig`: value {width,height}; JSON form value.

- `mintcoil-timezone-wheel`: value {utc,zone,localDate,localTime}; JSON form value.
- `mintcoil-file-digest`: value {name,size,state,digest}; compute(), clear(); digest or null form value.
- `mintcoil-fraction-drums`: value {numerator,denominator,reduced,outputNumerator,outputDenominator}; ratio string form value.

- `mintcoil-byte-budget`: value string; bytes; limit; real form validity and string value.
- `mintcoil-line-height`: value 1–2 in 0.1 steps; numeric form string.
- `mintcoil-dedup-rack`: value {entries,ignoreCase,deduplicate,output,duplicates}; JSON form value.

- `mintcoil-collation-dial`: value {locale,labels,sorted}; sorted JSON form value.
- `mintcoil-logic-gate`: value {a,b,mode,result}; JSON form value.
- `mintcoil-keyboard-mode`: value {mode,text}; JSON form value; native inputMode.

- `mintcoil-range-select`: value selected token labels; JSON form value.
- `mintcoil-cursor-guide`: value {text,start,end,selected}; JSON form value.
- `mintcoil-table-transpose`: value {matrix,transposed,output}; transposed or original JSON matrix form value.

- `mintcoil-slug-stamp`: value {title,ascii,preview,applied,slug}; applied string or null form value.
- `mintcoil-repeat-step`: value 0–100; numeric form value.
- `mintcoil-grapheme-meter`: value string; count; limit; actual form validity.

- `mintcoil-color-format`: value {color,mode,formatted}; formatted string form value.
- `mintcoil-draft-baseline`: value {baseline,draft,dirty}; committed baseline form value.
- `mintcoil-delimiter-switch`: value {text,delimiter,trim,tokens}; JSON token array form value.

- `mintcoil-field-state`: value {mode,text}; actual required validity, included string or null form value.
- `mintcoil-timecode-gear`: value {frames,fps,timecode}; JSON form value.
- `mintcoil-focus-rail`: value selected action; focusedChoice; string form value.

- `mintcoil-relative-time`: value {offset,unit,locale,formatted}; formatted string form value.
- `mintcoil-image-probe`: value {name,state,width,height}; decoded JSON or null form value.
- `mintcoil-phrase-seal`: phrase; value {matches,confirmed}; confirmed string or null form value.
- `mintcoil-final-proof`: value {draft,reviewed,confirmed}; confirmed immutable JSON snapshot or null form value.
