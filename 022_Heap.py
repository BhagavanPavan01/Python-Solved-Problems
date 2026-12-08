

# ================== Heap =====================

import heapq

heap = []

# append an elements

heapq.heappush(heap, 50)
heapq.heappush(heap, 1)
heapq.heappush(heap, 70)
heapq.heappush(heap, 90)
heapq.heappush(heap, 500)
heapq.heappush(heap, 5045)
heapq.heappush(heap, 2)
heapq.heappush(heap, 30)
heapq.heappush(heap, 54)
heapq.heappush(heap, 87)
heapq.heappush(heap, 98)
heapq.heappush(heap, 85)
heapq.heappush(heap, 25)
heapq.heappush(heap, 15)
heapq.heappush(heap, 35)


#  pop the element  using smallest element in the heap 
print(heapq.heappop(heap))          # out:   1

# how manu least values we get in this heap  using this function ----->   nlargest()

print(heapq.nlargest(2,heap))       # out:  [5045, 500]

#  how we can het n smallest elements in heap using this function ------>  nsmallest()

print(heapq.nsmallest(2,heap))      # out:   [2, 15]


# ==========================================================================================

# creating list data structure to heap data structure using this function ----->  heapify()

arr = [5,2,5,4,6,8,7,3,1,20,50,6,80,70,60]

heapq.heapify(arr)

print(arr)