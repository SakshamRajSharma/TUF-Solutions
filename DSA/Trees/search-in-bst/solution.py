class Solution:
    def searchBST(self, root, val):
        while root:
            if root.data == val:
                return root
            elif val < root.data:
                root = root.left
            else:
                root = root.right

        return None