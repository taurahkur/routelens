"""Answers for the 24 Urban Building Energy Stock v3 questions."""
import json

CSV = "SRC_e962e3fc4df4"
RM = "SRC_89ab1f7a4441"
NOTE = "SRC_63cc71defad6"

A = {}

A["0c1794db-da2d-4452-b3a2-4e832094ddad"] = (
    "Total_Building_Area has only 4 distinct values across all 812,636 data rows, so it is not a unique key and "
    "joining simulations on it would multiply rows catastrophically. It is a configuration dimension that is shared by "
    "hundreds of thousands of rows, so it can only be used as a grouping attribute, not as an identifier.",
    [(CSV, "column Total_Building_Area, all 812,636 data rows (CSV line 1 is the header)",
      "only 4 distinct values occur across 812,636 rows"),
     (NOTE, "SourceNote.txt, paragraph on source status",
      "the study describes physics-based jEPlus/EnergyPlus simulations, not a municipal address census")])

A["0e5910dd-11ac-4688-b476-8f80d528a572"] = (
    "The workbook gives Total_Building_Area the unit kWh/year, which is an energy unit and not an area unit, even "
    "though the description calls it the total area of the building used to calculate energy use per unit area. That "
    "unit cannot be used as a floor-area measure without resolving the inconsistency first, because treating an "
    "energy figure as square metres would corrupt every per-area calculation built on it.",
    [(RM, "sheet ReadMe, row Total_Building_Area, column Unit",
      "the documented unit is kWh/year while the description calls the field the total area of the building"),
     (NOTE, "SourceNote.txt, paragraph on preserving source values",
      "preserve name and unit discrepancies and do not silently repair source values")])

A["125fe809-2cb5-4372-9894-0e6558d72e10"] = (
    "The first data record on CSV line 2 has Lighting_Density 7 W/m2. For 160.5 m2 that is 7 x 160.5 = 1,123.5 W of "
    "installed lighting power, i.e. 1.1235 kW. Operated for 2,670 hours per year at full power that is 1.1235 x 2,670 = "
    "2,999.75 kWh of annual lighting energy.",
    [(CSV, "CSV line 2, column Lighting_Density", "value 7 W/m2 in the first data record"),
     (RM, "sheet ReadMe, row Lighting_Density, column Unit", "Lighting_Density is documented in W/m2"),
     (CSV, "hypothetical 160.5 m2 floor area, 2,670 operating hours",
      "7 x 160.5 = 1,123.5 W = 1.1235 kW, and 1.1235 x 2,670 = 2,999.75 kWh per year")])

A["1724856f-448d-4a42-a653-a023f544c3cb"] = (
    "CSV lines 3 and 4 are both Detached with Total_Building_Area 130.81. Going from line 4 to line 3 the EUI falls "
    "from 616.90 to 41.45 kWh/m2/year, a change of -93.28 per cent. That change cannot be attributed to the HVAC "
    "parameter alone: HVAC_Efficiency does differ, 0.7 on line 4 versus 3.9 on line 3, but the two configurations also "
    "differ in Wall_Insulation_U-Value (0.7 versus 0.35), Domestic_Hot_Water_Usage (2.5 versus 0.5), Lighting_Density "
    "(5 versus 1), Equipment_Density (21 versus 6) and Window_to_Wall_Ratio (50 versus 30 per cent), so the comparison "
    "is multi-parameter and not a controlled effect.",
    [(CSV, "CSV lines 3 and 4, column Energy_Use_Intensity",
      "line 3 EUI 41.451459 and line 4 EUI 616.898230, a change of -93.28% from line 4 to line 3"),
     (CSV, "CSV lines 3 and 4, columns HVAC_Efficiency, Wall_Insulation_U-Value, Domestic_Hot_Water_Usage, Lighting_Density, Equipment_Density, Window_to_Wall_Ratio",
      "line 3: HVAC 3.9, wall 0.35, hot water 0.5, lighting 1, equipment 6, window-to-wall 30; line 4: 0.7, 0.7, 2.5, 5, 21, 50"),
     (CSV, "CSV lines 3 and 4, columns Building_Type and Total_Building_Area",
      "both are Detached with area 130.81, so type and area are held constant but the other inputs are not")])

A["1f683eb8-febb-44a9-a268-f5b235e82075"] = (
    "The all-row mean EUI is 215.53 kWh/m2/year. Averaging the two weather-group means equally gives 215.51, so the "
    "shortcut understates the all-row mean by only 0.02 here, because the two groups are almost the same size: "
    "408,670 Historical rows against 403,966 rows for the 2030 weather file. The shortcut would only be a serious error "
    "if the groups were very unequal in size.",
    [(CSV, "column Energy_Use_Intensity over all 812,636 data rows", "all-row mean 215.526211, i.e. 215.53"),
     (CSV, "column Weather_File grouped into Historical and 2030, group means of Energy_Use_Intensity",
      "Historical mean 217.912623 over 408,670 rows and 2030 mean 213.112010 over 403,966 rows; equal weighting gives 215.512317, i.e. 215.51"),
     (NOTE, "SourceNote.txt, paragraph on simulation rows", "the rows are simulation configurations, not real buildings")])

A["26d00e48-fad6-4314-8386-2196ae87aafa"] = (
    "Yes, it reproduces the reported value exactly. Using the explicit assumption that the line 2 area means square "
    "metres, (13,009.29 / 0.8 x 1.1 + 6,813.844 x 1.83) / 107.69 evaluates to 281.8934745101681, and the reported "
    "Energy_Use_Intensity on that line is also 281.8934745101681. Rounded to two decimals both give 281.89, a "
    "difference of 0.00.",
    [(CSV, "CSV line 2, columns Total_Heating_Energy, HVAC_Efficiency, Heating_Primary_Conversion_Factor, Total_Electricity_Energy, Electricity_Primary_Conversion_Factor, Total_Building_Area",
      "values 13009.29, 0.8, 1.1, 6813.844, 1.83 and 107.69"),
     (CSV, "CSV line 2, column Energy_Use_Intensity",
      "reported 281.8934745101681; the stated formula evaluates to 281.8934745101681, so both round to 281.89")])

A["300bf545-6758-49eb-a8b1-d8d97a2552ca"] = (
    "The first record's Domestic_Hot_Water_Usage is 0.5 litre/m2/day, so for 160.5 m2 the draw is 80.25 litres per day "
    "and 80.25 x 365 = 29,291.25 litres per year. With density 1 kg/L, heat capacity 4.186 kJ/(kg K) and a 35 K rise "
    "the useful energy is 29,291.25 x 4.186 x 35 = 4,291,461 kJ, which is 1,192.07 kWh. At a constant boiler "
    "efficiency of 0.8 the annual input energy is 1,192.07 / 0.8 = 1,490.09 kWh.",
    [(CSV, "CSV line 2, column Domestic_Hot_Water_Usage", "value 0.5 in the first data record"),
     (RM, "sheet ReadMe, row Domestic_Hot_Water_Usage, column Unit", "documented unit litre/m2/day"),
     (CSV, "hypothetical 160.5 m2, density 1 kg/L, 4.186 kJ/(kg K), 35 K rise, efficiency 0.8",
      "80.25 L/day and 29,291.25 L/year give 1,192.07 kWh useful and 1,490.09 kWh input")])

A["332b362d-7b4c-4fdc-aa49-3c4874d1e331"] = (
    "There is exactly one mismatching header pair. The workbook names the field Heating_Usage, but the CSV column is "
    "called Heating_Energy, so a lookup for Heating_Usage fails. Every other workbook parameter name matches a CSV "
    "header exactly, so the fix is to map Heating_Usage to Heating_Energy and record that alias rather than renaming "
    "the source column.",
    [(RM, "sheet ReadMe, column CSV_Paramters_Name",
      "the parameter list contains Heating_Usage and no Heating_Energy entry"),
     (CSV, "header row, CSV line 1",
      "the 31 columns include Heating_Energy and no Heating_Usage column"),
     (CSV, "header row compared with the ReadMe parameter list",
      "apart from Heating_Usage versus Heating_Energy, every documented parameter name matches a CSV header")])

A["3534cde7-793b-4c07-acdb-959b4c42ee0f"] = (
    "Applying an HVAC_Efficiency upper bound of 4 to the 20,342 shortlisted rows would exclude 11,081 of them and "
    "leave 9,261. It is not a harmless formatting change: it removes more than half of the shortlist, because the "
    "shortlist only requires HVAC_Efficiency at or above 3.5 and many of the qualifying rows sit between 4 and 4.5.",
    [(CSV, "shortlist rows (Historical weather, Terraced, renewable Yes, HVAC_Efficiency >= 3.5, Wall_Insulation_U-Value <= 0.35)",
      "20,342 shortlisted rows"),
     (CSV, "shortlisted rows, count with HVAC_Efficiency > 4 and count with HVAC_Efficiency <= 4",
      "11,081 rows exceed 4 and 9,261 remain at or below 4"),
     (CSV, "all data rows, column HVAC_Efficiency", "the CSV maximum is 4.5, above the workbook's documented ceiling of 4")])

A["3f57d36f-903d-4830-905e-d2e8a38bfb7d"] = (
    "Occupancy_Level is a headcount in people, not a density per square metre. The workbook gives its unit as Person, "
    "and the description says it is the number of people regularly occupying the building, so it must not be "
    "multiplied by floor area.",
    [(RM, "sheet ReadMe, row Occupancy_Level, column Unit", "unit is Person"),
     (RM, "sheet ReadMe, row Occupancy_Level, column Description",
      "described as the number of people regularly occupying the building"),
     (RM, "sheet ReadMe, row Equipment_Density, column Unit",
      "by contrast Equipment_Density is W/m2, so the two fields are on different dimensions")])

A["4f8a6762-e487-4eff-a17e-1439774d3641"] = (
    "This supplied version 3 CSV has 812,636 data rows below the header. That is not a count of real homes surveyed: "
    "the rows are physics-based simulation configurations produced with jEPlus and EnergyPlus from construction "
    "templates, so the figure counts modelled configurations rather than dwellings.",
    [(CSV, "data rows below CSV line 1", "812,636 data rows"),
     (NOTE, "SourceNote.txt, paragraph on source status",
      "the study describes physics-based simulations using jEPlus/EnergyPlus and construction templates, not a municipal address census")])

A["50c85974-22e1-408e-8d20-0000b21a8a1f"] = (
    "No. The workbook gives Photovoltaic_Power the unit kWh/year and describes it as energy generated annually, so the "
    "column holds annual energy, not power in kW. A chart labelling it kW because of the column name contradicts the "
    "supplied dictionary; the supported label is kWh per year.",
    [(RM, "sheet ReadMe, row Photovoltaic_Power, column Unit and Description",
      "unit kWh/year and description says energy generated annually by photovoltaic systems"),
     (CSV, "CSV line 3, column Photovoltaic_Power",
      "value 1233.25 in an annual-energy column, consistent with kWh/year rather than a kW rating")])

A["5fece190-b44d-415c-9c65-c9e5fdfa723d"] = (
    "20,342 simulation rows meet the shortlist: Historical weather, Building_Type Terraced, Renewable_Energy_Usage Yes, "
    "HVAC_Efficiency at least 3.5 and Wall_Insulation_U-Value at most 0.35. These are simulation configurations, not "
    "unique real buildings.",
    [(CSV, "all 812,636 data rows filtered on Weather_File, Building_Type, Renewable_Energy_Usage, HVAC_Efficiency, Wall_Insulation_U-Value",
      "20,342 rows satisfy all five shortlist conditions"),
     (NOTE, "SourceNote.txt, paragraph on simulation rows",
      "the rows are simulation configurations rather than distinct real buildings")])

A["675135cc-0a6d-49b4-8774-c33cdc0cc064"] = (
    "Zero rows disagree: across all 812,636 data rows the Simple_Building_Energy_Rating letter always matches the "
    "first letter of Building_Energy_Rating. That agreement does not prove these are official certificates for real "
    "addresses, because both fields are outputs of the same simulation runs and the dataset is a physics-based energy "
    "stock model, not an address-level certificate register.",
    [(CSV, "columns Simple_Building_Energy_Rating and Building_Energy_Rating, all 812,636 rows",
      "0 rows where the simple rating letter differs from the first letter of the detailed rating"),
     (CSV, "CSV line 2 and line 3, rating columns",
      "the first record has D versus D2 and the second A versus A1, showing the simple rating is the detailed rating truncated"),
     (NOTE, "SourceNote.txt, paragraph on source status",
      "the workbook and CSV are a simulation study, not a municipal address census or certificate register")])

A["6bacba06-7493-4abb-820a-e94f7a3b28a2"] = (
    "Not exactly. For CSV line 3, lighting 319.98 plus equipment 2,335.5 minus photovoltaic generation 1,233.25 gives "
    "1,422.23 kWh, against a reported Total_Electricity_Energy of 1,483.884 kWh, so the gap is 61.65 kWh. That gap "
    "cannot be assigned to a named missing component from the supplied workbook, because the dictionary describes the "
    "electricity total only in general terms and does not enumerate its parts.",
    [(CSV, "CSV line 3, columns Interior_Lighting_Energy, Interior_Equipment_Energy, Photovoltaic_Power, Total_Electricity_Energy",
      "319.98 + 2335.5 - 1233.25 = 1422.23 against a reported total of 1483.884, a gap of 61.654 kWh"),
     (RM, "sheet ReadMe, row Total_Electricity_Energy",
      "the description only calls it the total electrical energy consumed annually and names no sub-components")])

A["7320ef84-d64d-4174-aff6-c85f158d5ea0"] = (
    "The first record's Domestic_Hot_Water_Usage is 0.5 litre/m2/day. For a hypothetical 160.5 m2 building that is "
    "80.25 litres per day, and over 365 days it is 29,291.25 litres per year.",
    [(CSV, "CSV line 2, column Domestic_Hot_Water_Usage", "value 0.5 in the first data record"),
     (RM, "sheet ReadMe, row Domestic_Hot_Water_Usage, column Unit", "documented unit litre/m2/day"),
     (CSV, "hypothetical 160.5 m2 over 365 days", "0.5 x 160.5 = 80.25 L/day and 80.25 x 365 = 29,291.25 L/year")])

A["884b9cbd-a0aa-4273-800b-620f2895cbd8"] = (
    "For the first data record on CSV line 2, Heating_Energy 9,548.84 plus Water_Systems_Energy 3,460.44 gives "
    "13,009.28 kWh. The reported Total_Heating_Energy is 13,009.29 kWh, so the difference is 0.01 kWh, a rounding "
    "residual at the published precision rather than a missing component.",
    [(CSV, "CSV line 2, columns Heating_Energy, Water_Systems_Energy, Total_Heating_Energy",
      "9548.84 + 3460.44 = 13009.28 against a reported total of 13009.29, a gap of 0.01 kWh"),
     (RM, "sheet ReadMe, row Total_Heating_Energy, column Description",
      "the total is described as including heating and water, which is why the two parts sum to it")])

A["8ae7968d-cec5-477f-87c0-df83c84cfe2b"] = (
    "No, rounding first changes the 36th selection. On full-precision EUI the 36th shortlisted configuration is CSV "
    "line 459140 with EUI 13.6722377, whereas sorting on EUI rounded to two decimals selects CSV line 351531 with EUI "
    "13.6743704. Both values round to 13.67, so they tie under two-decimal rounding and the CSV-line tie-break then "
    "puts line 351531 first, because 351531 is the lower line number. The difference is caused entirely by discarding "
    "the precision that separated the two rows.",
    [(CSV, "shortlist ranked by full-precision Energy_Use_Intensity then CSV line",
      "the 36th row is CSV line 459140 with EUI 13.6722377"),
     (CSV, "shortlist ranked by Energy_Use_Intensity rounded to two decimals then CSV line",
      "the 36th row becomes CSV line 351531 with EUI 13.6743704, because 13.67 is shared and the lower line number wins the tie-break")])

A["c718ec3d-c8eb-4404-86c9-769685523323"] = (
    "Window_to_Wall_Ratio is 30 per cent on CSV line 3 and 50 per cent on CSV line 4. For a hypothetical 41.2 m2 wall "
    "the glazed area is 12.36 m2 on line 3 and 20.60 m2 on line 4, an increase of 8.24 m2.",
    [(CSV, "CSV lines 3 and 4, column Window_to_Wall_Ratio", "30 on line 3 and 50 on line 4"),
     (RM, "sheet ReadMe, row Window_to_Wall_Ratio, column Unit", "documented unit is percent"),
     (CSV, "hypothetical 41.2 m2 wall", "41.2 x 0.30 = 12.36 m2 and 41.2 x 0.50 = 20.60 m2, an increase of 8.24 m2")])

A["cd0ab38e-7bf4-4b2b-87c2-1e4c4392ed4f"] = (
    "Within Historical weather the mean EUI is 266.23 kWh/m2/year where Renewable_Energy_Usage is No, over 160,446 "
    "rows, and 186.68 where it is Yes, over 248,224 rows, so Yes minus No is -79.55 kWh/m2/year. That comparison does "
    "not isolate the causal effect of installing renewables: the two groups are not matched on the other inputs, and "
    "these are deterministic simulation outputs rather than observed buildings, so the difference is an association "
    "between configuration groups, not a measured intervention effect.",
    [(CSV, "rows with Weather_File Historical, grouped by Renewable_Energy_Usage, mean of Energy_Use_Intensity",
      "No: 266.233811 over 160,446 rows; Yes: 186.678974 over 248,224 rows"),
     (CSV, "difference of the two Historical group means", "186.68 - 266.23 = -79.55 kWh/m2/year"),
     (NOTE, "SourceNote.txt, paragraph on source status",
      "the data are physics-based simulations, so group differences are not field measurements of an intervention")])

A["e09a874e-c818-4cb0-943d-6c846c52a218"] = (
    "The Historical weather case has 408,670 data rows and the 2030 case has 403,966. The 2030 label identifies a "
    "future weather scenario used as a simulation input, not a year for which meter readings exist, so these are "
    "modelled configurations under two weather files rather than observed consumption in either period.",
    [(CSV, "column Weather_File, all 812,636 data rows", "Historical 408,670 rows and 2030 403,966 rows"),
     (RM, "sheet ReadMe, row Weather_File, column Description",
      "described as climate data used for simulating the building's performance"),
     (NOTE, "SourceNote.txt, paragraph on source status",
      "the study is a set of physics-based simulations, not a record of metered consumption")])

A["ee1d88fb-cfcd-4e76-b9c5-5d5468a4b000"] = (
    "The workbook documents an HVAC parameter range of 0.45 to 4, but the CSV actually runs from a minimum of 0.3 to a "
    "maximum of 4.5. 30,960 rows fall below the documented floor of 0.45 and 162,061 rows exceed the documented "
    "ceiling of 4.",
    [(CSV, "column HVAC_Efficiency, all 812,636 data rows", "minimum 0.3 and maximum 4.5"),
     (CSV, "column HVAC_Efficiency counted against the documented range",
      "30,960 rows are below 0.45 and 162,061 rows are above 4"),
     (RM, "sheet ReadMe, row HVAC_Efficiency, column Unit", "the documented range is 0.45 to 4")])

A["f3229933-8a3b-4f24-9d3c-5c1bbcac4cdc"] = (
    "No, they must not be added together. Total_Heating_Energy is already the total that includes heating and water, "
    "so Heating_Energy and Water_Systems_Energy are its components rather than separate demands. Adding all three "
    "would double-count: on CSV line 2 the two components sum to 13,009.28 kWh against a reported Total_Heating_Energy "
    "of 13,009.29 kWh.",
    [(RM, "sheet ReadMe, row Total_Heating_Energy, column Description",
      "described as the total annual energy usage for heating that includes heating and water"),
     (CSV, "CSV line 2, columns Heating_Energy, Water_Systems_Energy, Total_Heating_Energy",
      "the components 9548.84 and 3460.44 already sum to 13009.28, equal to the reported total within 0.01")])

A["ff5faa73-fa03-42b8-bab8-a3e7ed94cdc8"] = (
    "The lowest-EUI shortlisted configuration is on CSV line 6944, with a reported Energy_Use_Intensity of "
    "11.15 kWh/m2/year at full precision (11.1542065).",
    [(CSV, "shortlist filtered on Historical weather, Terraced, renewable Yes, HVAC_Efficiency >= 3.5, Wall_Insulation_U-Value <= 0.35, ranked by full-precision Energy_Use_Intensity",
      "the lowest-EUI row is CSV line 6944 with EUI 11.1542065, i.e. 11.15 to two decimals"),
     (CSV, "CSV line 6944, columns HVAC_Efficiency and Wall_Insulation_U-Value",
      "HVAC_Efficiency 4.5 and Wall_Insulation_U-Value 0.3, so the row satisfies both numeric shortlist bounds")])

if __name__ == "__main__":
    print(len(A), "answers")
    for k, (txt, ev) in A.items():
        assert 36 == len(k), k
        assert len(ev) >= 1 and all(len(e) == 3 for e in ev), k
    json.dump({k: {"answer": v[0],
                   "evidence": [{"source_id": s, "locator": l, "claim": c} for s, l, c in v[1]]}
               for k, v in A.items()},
              open(r"C:\Users\TAURAHKUR\Tech4Good_work\ubest\answers_ubest.json", "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    print("wrote answers_ubest.json")
