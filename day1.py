### subarry product less then k####
class solution:
    def numsubarryproductlessthenk(self,num,k):
        for i in range(len(num)):
            count=0
            for j in range(i,len(num)):
                total=1
                total*=[j]
                if total<k:
                    count+=1
        return count   


 ######subarray sum equal to k#####   
class solution:
    def subarraysum(self,nums,k):
        count=0
        for i in range(len(nums)):
            total=0
            for j in range(i,len(nums)):
                total+=nums[j]
                if total==k:
                    count+=1
        return count
