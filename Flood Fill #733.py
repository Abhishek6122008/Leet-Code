class Solution(object):
    def floodFill(self, image, sr, sc, newColor):
        rows = len(image)
        cols = len(image[0])
        startColor = image[sr][sc]

        # If the starting color is already newColor, nothing to do
        if startColor == newColor:
            return image

        def dfs(r, c):
            # 1. paint current cell
            image[r][c] = newColor

            # 2. explore 4 directions
            directions = [(1,0), (-1,0), (0,1), (0,-1)]
            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                # check bounds AND same starting color
                if 0 <= nr < rows and 0 <= nc < cols and image[nr][nc] == startColor:
                    dfs(nr, nc)

        dfs(sr, sc)
        return image
