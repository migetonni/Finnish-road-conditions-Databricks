dbutils.notebook.run(
    "/Users/mixu03@gmail.com/finnish road cond/src/ingest_road_data",
    timeout_seconds=0
)

dbutils.notebook.run(
    "/Users/mixu03@gmail.com/finnish road cond/src/silver_layer",
    timeout_seconds=0
)


dbutils.notebook.run(
    "/Users/mixu03@gmail.com/finnish road cond/src/gold_layer",
    timeout_seconds=0
)
