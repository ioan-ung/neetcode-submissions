class Solution {
    maxSubArray = function(nums) {
    let maxSum = -1e9,currSum = -1e9;
    for(let num of nums){
      currSum = Math.max(currSum,0);
      currSum += num;
      maxSum = Math.max(currSum,maxSum);
    }
    return maxSum;
};
}
