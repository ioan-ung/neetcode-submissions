class Solution {
    /**
     * @param {number[]} prices
     * @return {number}
     */
    maxProfit = function(prices) {
    let left = 0,right = 0,n = prices.length,maxi = 0;
    while(right < n){
      maxi = Math.max(maxi,prices[right] - prices[left]);
      if(prices[left] > prices[right])
        left = right;
      ++ right;
    }
    return maxi;
}
}
