from os import system, listdir

cookie='1a_0YAqhuCJWLY486UdoxI-yU4Zbt7J9xckk14kr1B062F7dBXPYGSIXNQhLhhDRCLLPKA42IYepvUAtClRFod71XBZH-FY5UbAxx2vxAhHBqmwEVq3Kfw3q_mq3UKXyOK9qg3OfRSiGE-jdFMxlkAYqHwdnULw3C6We14cK_jseLjg7lWJqK3vHpLGuoaAOPewRxwPPD6kWQHhRXSsEchw'
def Generate_image(prompt):
    
    command=f'python -u BingImageCreator --prompt "{prompt}" -U "{cookie}"'
    system(command)
    return listdir('output')

Generate_image('a horse and a dog')