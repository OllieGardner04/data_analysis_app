row = 0
col = 0

nrow = 1
ncol = 1

nwidget = 1

layout = [["."]]

for i in layout: print(i)

print("\n")

def iterate(layout, nrow, ncol, nwidget):
    rowLens = [len(i) for i in layout]

    ncol = max(rowLens)
    nrow = len(rowLens)

    colLens = [0 for i in range(nrow)]

    for i in range(nrow):
        count = 0

        for j in range(ncol):
            try:
                itemAt = layout[i][j]

                colLens[i] += 1
            except:
                pass

    for i in range(colLens.count(0)): colLens.remove(0)

    if nrow == ncol:
        if nwidget == nrow * ncol:
            #new col#
            
            layout[0].append(".")
        elif rowLens[-1] < rowLens[0]:
            #add to bottom row#

            layout[-1].append(".")
    elif nrow < ncol:
        if colLens[-1] == colLens[0]:
            #new row#

            layout.append(["."])
        elif colLens[-1] < colLens[0]:
            #add to right col#

            layout[rowLens.index(min(rowLens))].append(".")

    for i in layout: print(i)

    print("\n")

    nwidget += 1

    return layout, nrow, ncol, nwidget

layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
layout, nrow, ncol, nwidget = iterate(layout, nrow, ncol, nwidget)
