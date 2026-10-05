

class Solution:
    def levelOrder(self, root):
        if not root:
            return []
        
        result = []
        queue = [root]   
        head = 0         
        
        while head < len(queue):
            level_size = len(queue) - head
            level = []
            
            for _ in range(level_size):
                node = queue[head]
                head += 1
                level.append(node.val)
                
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            
            result.append(level)
        
        return result