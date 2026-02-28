import metalParams

if __name__ == '__main__':
    params = metalParams.MetalParams()
    params = params.read_json()
    print(params)
