import heapq


def solution(scoville, K):
    count=0
    heapq.heapify(scoville)
    
    while scoville:    
        if scoville[0] >= K:
            return count
            
        elif len(scoville)>=2 and scoville[0]<K :
            count+=1
            mix=heapq.heappop(scoville)  # 제일 작은 값
            mix+=heapq.heappop(scoville)*2 # 두번 째로 작은 값
            heapq.heappush(scoville,mix) # 계산해서 넣음
            
        elif len(scoville)==1 and scoville[0]<K:
            return -1
    return -1
            


