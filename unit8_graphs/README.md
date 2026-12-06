# Unit 8 Discussion: Streaming Recommendations with BFS and DFS

## Overview

This assignment compares breadth-first search (BFS) and depth-first search (DFS) using a streaming recommendation graph.

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Implement DFS using recursion
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.
7. Compare BFS and DFS on the same recommendation graph.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.



## My reflection

I used a streaming catalog to see how BFS and DFS could suggest different titles even when they started from the same show. BFS used a queue to check direct connections first. DFS used recursion to follow a chain of similar titles before coming back to check another branch. In my example, DFS reached *Midnight Frequencies* before it got to *Shoreline Stories*, even though *Shoreline Stories* was directly connected to the starting title.

The trickiest part was making sure a title did not show up twice. *City Signals* had more than one path leading to it, so I marked titles as visited when I queued them in BFS and when I entered them in DFS. The self-loop test helped me confirm that neither search would get stuck revisiting a title.

I would use BFS to build a short list of titles closely related to something a viewer just watched. I would use DFS in a discovery feature where following a longer chain might lead to a niche show. If the platform wanted the most popular matches first, I would rank the candidates separately using ratings or viewing data.
