resource "local_file" "ansible_inventory" {
  filename = "${path.module}/../../../shared/inventory/memos.yml"

  content = yamlencode({
    all = {
      children = {
        memos = {
          hosts = {
            memos-lxc = {
              ansible_host = module.lxc.ip_address
              ansible_user = "root"
            }
          }
        }
      }
    }
  })
}
