import pandas

def read_message(url):

    tables = pandas.read_html(url, encoding="utf-8")

    #defining and cleaning dataframe
    df = tables[0]
    df = df.iloc[1:]
    df.columns = ["x","char","y"]
    df["x"] = df["x"].astype(int)
    df["y"] = df["y"].astype(int)

    #This section is constructing the grid
    max_x = df["x"].max()
    max_y = df["y"].max()

    grid = [[" " for _ in range(max_x + 1)] for _ in range(max_y + 1)]

    #convert dataframe object to dictionary for easy data retrieval
    data = df.to_dict("records")
    for item in data:
        x = item["x"]
        y = item["y"]
        grid[y][x] = item["char"]

    #original image was upside down, so used reversed()
    for row in reversed(grid):
        print("".join(row))

read_message(input("Enter URL: "))