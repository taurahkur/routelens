"""Answers for the USGS King County point cloud, teaching grids and the last Montreal items."""
import json

LAZ = "SRC_43a81f2c544c"
META = "SRC_ba4d4f7707e8"
LIDARQC = "SRC_f7c1c25978c4"
CAT = "SRC_739c09237a6c"
GMIN = "SRC_eef2ede17e57"
GMAX = "SRC_ab27302fdbf5"
GRID = "SRC_736da2a3bcf3"
CUR = "SRC_0de361fa3c73"
COVER = "SRC_802b7f615d88"
DICT = "SRC_38ac8a9325e9"

A = {}

A["9215659b-3154-43a2-9be4-9ad6c0f675b0"] = (
    "The tile contains 6,373,072 point records. That is a count of laser returns, not of buildings, and a draft that "
    "equates the two is wrong because every surface is sampled many times and each return is a separate record.",
    [(LAZ, "Survey.laz, LAS 1.4 public header, 64-bit point count", "6,373,072 records at point format 6"),
     [(LAZ, "Survey.laz, classification column", "6,373,072 records split across classes 1, 2, 7, 9, 18 and 20")][0],
     (GRID, "ReadingGuide.md, opening paragraph", "this is not a current building or tree inventory")])

A["891eeaf0-e4e6-47ce-9ae4-947adaac1d09"] = (
    "6,321,269 records are first returns, which is 99.19 per cent of the 6,373,072 records in the tile. It is a record "
    "statistic only and says nothing about the number of objects on the ground.",
    [(LAZ, "Survey.laz, return_number field", "6,321,269 records carry return number 1"),
     (LAZ, "Survey.laz, all records", "6,321,269 of 6,373,072 is 99.1872%"),
     (GRID, "ReadingGuide.md, opening paragraph", "the records describe a point cloud, not an inventory of objects")])

A["8d950ba0-a72d-42cf-8802-b14d47ff390e"] = (
    "There are 419,634 class-2 records. Their elevations run from 5.94 to 31.59 in the source US survey feet, which is "
    "1.81 m to 9.63 m once converted, since one US survey foot is exactly 1200/3937 of a metre.",
    [(LAZ, "Survey.laz, classification field equal to 2", "419,634 records"),
     (LAZ, "Survey.laz, Z range of those records", "5.94 to 31.59 in the native vertical units"),
     (META, "SurveyMetadata.xml, abstract", "the data are projected in Washington State Plane North in US survey feet with NAVD88 Geoid 18 heights")])

A["917d20c9-3708-4254-b7d0-399679c22ee0"] = (
    "Keeping each source record once and retaining only those that are a first or a last return leaves 6,369,670 "
    "records. Simply adding the two totals is wrong because it gives 12,642,478, and 6,272,808 records are both a "
    "first and a last return, so they would be counted twice.",
    [(LAZ, "Survey.laz, return_number and number_of_returns", "first returns 6,321,269 and last returns 6,321,209, summing to 12,642,478"),
     (LAZ, "Survey.laz, records that are both first and last", "6,272,808 records, so the distinct union is 6,369,670"),
     (LIDARQC, "LidarQualityReport.txt, summary statistics", "the tile is delivered as single-return-dominant lidar, which is why the two sets largely coincide")])

A["69df102e-4242-4f81-b38a-0916e9bd8076"] = (
    "The screen removes 2,178,672 records and 4,194,400 remain. Your colleague's addition does not work: the withheld "
    "flag already covers 2,178,672 records, while class 7 accounts for 20,748 and class 18 for 2,143,054, and those "
    "2,163,802 noise and ignored-ground records sit inside the withheld set, so adding the three numbers double-counts "
    "them.",
    [(LAZ, "Survey.laz, withheld flag", "2,178,672 records are flagged withheld"),
     (LAZ, "Survey.laz, classification column", "class 7 has 20,748 records and class 18 has 2,143,054, fewer than the withheld total"),
     (GRID, "ReadingGuide.md, paragraph on teaching grids",
      "exclude records with the withheld flag or classification 7 or 18, and USGS class 7 is low noise with class 18 high noise")])

A["eb520e72-c648-428a-9d46-975f26d62b66"] = (
    "Class 1 covers 1,123,896 records. The classification does not establish that those returns are trees: the USGS "
    "definition of class 1 is processed but unclassified, which is an absence of a label rather than a vegetation "
    "label.",
    [(LAZ, "Survey.laz, classification field equal to 1", "1,123,896 records"),
     (GRID, "ReadingGuide.md, paragraph on classification definitions",
      "USGS class 1 is processed but unclassified, and these are classification codes rather than object identifiers"),
     (GRID, "ReadingGuide.md, opening paragraph", "the grids are not tree heights or a reconstruction of individual objects")])

A["09b82bdd-6c34-444b-8f24-46f380627272"] = (
    "The rectangle between the recorded extrema spans 4,499.99 feet by 4,499.99 feet, which is 20,249,910 square feet "
    "or 1,881,285.72 square metres. Dividing 6,373,072 records by that gives a mean of 0.3147 records per square foot, "
    "or 3.3876 records per square metre. That is only an average over the envelope and must not be presented as a "
    "uniform pulse density, because the returns are not spread evenly.",
    [(LAZ, "Survey.laz, X and Y extrema", "1,264,500.00 to 1,268,999.99 and 220,500.00 to 224,999.99 in US survey feet"),
     (LAZ, "Survey.laz, LAS 1.4 header point count", "6,373,072 records over 20,249,910 square feet"),
     (META, "SurveyMetadata.xml, abstract",
      "single swath nominal pulse spacing was designed at 0.50 m and the aggregate figure was 0.35 m, so realised density varies across the tile")])

A["c3724348-95af-4eba-95ba-0859f965c6fe"] = (
    "The horizontal coordinates and the elevations are both recorded in US survey feet: the file is in Washington State "
    "Plane North in US survey feet, with elevations on NAVD88 Geoid 18 also in US survey feet, and one US survey foot "
    "is exactly 1200/3937 of a metre. The raw x and y values cannot be put straight into a longitude and latitude map, "
    "because they are projected state-plane coordinates in feet, not geographic degrees.",
    [(META, "SurveyMetadata.xml, abstract",
      "the data were projected in Washington State Plane North in US survey feet on the NAD83 2011 horizontal datum and NAVD88 Geoid 18 vertical datum"),
     (GMIN, "class2_min_elevation_ftUS.tif, coordinate reference system",
      "the compound CRS names NAD83(2011) / Washington North (ftUS) with NAVD88 height (ftUS) - Geoid18 (ftUS)")])

A["2f7e8409-c799-4e6c-9b61-1cf5204527aa"] = (
    "Record them separately. The horizontal reference is NAD83(2011) / Washington North, projected in US survey feet, "
    "and the vertical reference is NAVD88 height in US survey feet using the Geoid18 model. Inventing a single EPSG "
    "code for the whole file would lose that split.",
    [(GMIN, "class2_min_elevation_ftUS.tif, CRS metadata",
      "COMPD_CS combining NAD83(2011) / Washington North (ftUS) with NAVD88 height (ftUS) Geoid18"),
     (META, "SurveyMetadata.xml, abstract", "the horizontal datum is NAD83 2011 and the vertical datum is NAVD88 Geoid 18"),
     (GRID, "ReadingGuide.md, paragraph on teaching grids", "coordinate and elevation units remain those of the source")])

A["b5196d31-f17e-4555-9098-0bd7b069c6b9"] = (
    "No. November 2021 is the publication date of the catalogue entry, not the survey date. The source project metadata "
    "gives the acquisition window as 1 April 2021 to 15 April 2021, and processing was completed on 3 August 2021.",
    [(CAT, "CatalogueItem.json, publicationDate and dateCreated",
      "the catalogue entry belongs to the 2021 publication cycle"),
     (META, "SurveyMetadata.xml, time period of content", "begin date 20210401 and end date 20210415"),
     (META, "SurveyMetadata.xml, process step dates", "processing was completed on 20210803")])

A["e7c1c500-77ec-47b5-8a13-79633b11c80a"] = (
    "848.75 in the source units is 258.70 metres, using one US survey foot as exactly 1200/3937 of a metre. It may not "
    "be described as the height of the tallest building: it is a single return elevation in a point cloud that also "
    "contains values far below ground, and the source guidance states these grids are not official surface models, "
    "tree heights or a reconstruction of individual objects.",
    [(LAZ, "Survey.laz, Z extrema", "the maximum Z is 848.75 in the native vertical units, with a minimum of -732.61"),
     (META, "SurveyMetadata.xml, abstract", "the vertical units are US survey feet on the NAVD88 Geoid 18 datum"),
     (GRID, "ReadingGuide.md, paragraph on teaching grids", "the grids are not official USGS DEM or DSM products, tree heights or object reconstructions")])

A["fc2b729f-aba4-4fc7-8a38-ade17fa97fd3"] = (
    "The minimum elevation is -732.61 in the source feet, which is -223.30 metres. That is not evidence of an "
    "underground structure: such values are stray returns below the ground surface in an unfiltered point cloud, and "
    "the source guidance says missing or extreme values must not be reinterpreted as a physical feature.",
    [(LAZ, "Survey.laz, Z extrema", "minimum Z -732.61 in native units, maximum 848.75"),
     (LAZ, "Survey.laz, classification column", "1,123,896 records are only processed and unclassified, so stray returns remain in the file"),
     (GRID, "ReadingGuide.md, paragraph on teaching grids", "no interpolation or gap-filling is performed and missing values remain missing")])

A["da7eabdb-9533-4cca-8234-a28f4f4997bf"] = (
    "No. The two teaching grids are organiser-made products, not official USGS terrain and surface models, and their "
    "difference is not an individual object height. The source guide states explicitly that these grids are not "
    "official USGS DEM or DSM products, tree heights or a reconstruction of individual objects.",
    [(GRID, "ReadingGuide.md, paragraph on teaching grids",
      "these organiser-made grids are not official USGS DEM/DSM products, tree heights or a reconstruction of individual objects"),
     (GMIN, "class2_min_elevation_ftUS.tif, grid definition", "a 452 by 452 grid of 10 US survey foot cells built by the exercise"),
     (GMAX, "eligible_max_elevation_ftUS.tif, grid definition", "the matching 452 by 452 grid of 10 US survey foot cells")])

A["e4482190-43fb-48bb-9a7b-7d239e295bc4"] = (
    "One cell covers 100 square US survey feet, which is 9.2903 square metres, because the cell is 10 by 10 US survey "
    "feet and one US survey foot is exactly 1200/3937 of a metre. Treating the 10 as metres would inflate the cell to "
    "100 square metres, roughly ten times too large.",
    [(GMAX, "eligible_max_elevation_ftUS.tif, affine transform", "cell size is 10 by 10 in the native US survey foot units"),
     (META, "SurveyMetadata.xml, abstract", "the project is in Washington State Plane North, US survey feet, and one US survey foot is 1200/3937 metre"),
     (GRID, "ReadingGuide.md, paragraph on teaching grids",
      "in each 10-US-survey-foot cell the grids store the lowest and highest eligible values, and units stay native")])

A["ce6bdea1-87d3-4dc1-a773-3396a8583816"] = (
    "12,985 cells carry both teaching-grid values, and in 12,982 of them the maximum exceeds the minimum. In the "
    "remaining 3 cells the two values are equal, and no cell has a maximum below its minimum.",
    [(GMIN, "class2_min_elevation_ftUS.tif, valid cells", "12,985 cells hold a class-2 minimum value"),
     (GMAX, "eligible_max_elevation_ftUS.tif, valid cells", "202,361 cells hold a maximum value, and the 12,985 class-2 cells are all inside that set"),
     (GMAX, "difference of maximum minus minimum on the joint cells", "12,982 cells positive, 3 equal to zero, none negative, differences from 0.0 to 245.61")])

A["260fc976-4d30-495c-8875-3cf11eb8f533"] = (
    "189,376 cells have a maximum value but no class-2 value. At 9.2903 square metres per cell that is 1,759,367.65 "
    "square metres, or 175.94 hectares. A blank class-2 cell does not mean its ground elevation is zero: the cell holds "
    "no eligible class-2 point at all, and the guide states no interpolation or gap-filling is performed and missing "
    "values are NaN.",
    [(GMAX, "eligible_max_elevation_ftUS.tif versus the class-2 minimum grid", "202,361 cells have a maximum and only 12,985 have a class-2 minimum, leaving 189,376 with no class-2 value"),
     (GMIN, "class2_min_elevation_ftUS.tif, nodata", "blank cells are NaN rather than zero"),
     (GRID, "ReadingGuide.md, paragraph on teaching grids", "no interpolation or gap-filling is performed and missing values are NaN")])

A["d9a580f4-d7dd-480e-b48c-c941165ef1cf"] = (
    "Yes, for these two they are consistent: the coverage table gives LaSalle the number 13 and Saint-Laurent the number "
    "27, which match the administrative unit numbers in the dictionary. The inconsistency in these files lies "
    "elsewhere, with L'Île-Bizard / Sainte-Geneviève numbered 22 in the coverage table while the dictionary lists it "
    "as 24.",
    [(COVER, "coverage.csv, rows for LaSalle and Saint-Laurent", "LaSalle is numbered 13 and Saint-Laurent 27, both marked as included"),
     (DICT, "dictionary.pdf, Unité géographique list", "Lasalle (13) and Saint-Laurent (27)"),
     (COVER, "coverage.csv, row for L'Île-Bizard / Sainte-Geneviève", "numbered 22, whereas the dictionary gives 24")])

A["e85a4ad9-f6c9-4748-abb1-23c3f0378726"] = (
    "No, zero is not a defensible tree count for Anjou. The coverage table records Anjou as not included in the unified "
    "file, with the last delivery marked as data not available, so the absence of Anjou rows means the data are "
    "missing rather than that the borough has no trees.",
    [(COVER, "coverage.csv, row 10 Anjou", "inclusion is no and the last delivery is recorded as données non disponibles"),
     (CUR, "current.csv, column ARROND_NOM", "no Anjou records appear in the consolidated snapshot"),
     (DICT, "dictionary.pdf, Unité géographique list", "Anjou is listed as administrative unit 10, so it is a real borough that is simply absent here")])

A["fa8d0b7d-6bb4-484c-8274-e10e3678c3a8"] = (
    "No. Date_Releve is the date of the last diameter measurement, so it records a survey occasion rather than when the "
    "tree was planted; using it as a planting date would make every tree look as if it had been planted on the day it "
    "was last measured.",
    [(DICT, "dictionary.pdf, Date_relevé field", "defined as the date of the last DHP measurement"),
     (DICT, "dictionary.pdf, DHP field", "DHP is the trunk diameter at breast height, measured 1.4 m above the highest ground level")])

if __name__ == "__main__":
    print(len(A), "answers")
    for k, (txt, ev) in A.items():
        assert len(k) == 36, k
        assert len(ev) >= 1 and all(len(e) == 3 for e in ev), k
    json.dump({k: {"answer": v[0],
                   "evidence": [{"source_id": s, "locator": l, "claim": c} for s, l, c in v[1]]}
               for k, v in A.items()},
              open(r"C:\Users\TAURAHKUR\Tech4Good_work\kc\answers_kc.json", "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    print("wrote answers_kc.json")
