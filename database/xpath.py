title= '//h1[@id="main-title"]'
rating= '//div[@data-testid="reviews-and-ratings"]/div[@class="flex items-center mr2"]/span[@class="w_iUH7"]' # split this " " and [0] is the rating and [-1] is the number of reviews
price= '//span[@data-seo-id="hero-price"]'  # selling price
originalprice= '//span[@data-seo-id="strike-through-price"]' # original price if exists else same as sales price

descriptionstart= '//hr[@id="product-description-divider-top"]' # this is the description start
descriptionend= '//div[@id="product-description-divider-bottom"]' # this is the description end
# get the description as all the text between the descriptionstart and descriptionend
image= '//div[@data-testid="media-thumbnail"]/img'# src of this is the image url list of images





