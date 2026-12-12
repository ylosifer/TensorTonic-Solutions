def chunk_document(text, chunk_size, overlap):
    """
    Returns: normalized overlapping text chunks
    """
    ans=[]
    s=""
    words=text.split()
    c=0
    l=0
    i=0
    while i<len(words):
        if(c==chunk_size):
            i=l
            ans.append(s.rstrip());
            s=""
            c=0
        else:
            s=s+words[i]+" "
            c=c+1
            if(c==chunk_size-overlap):
                l=i+1
            i=i+1
    if(s!=""):
        ans.append(s.rstrip())
    return ans